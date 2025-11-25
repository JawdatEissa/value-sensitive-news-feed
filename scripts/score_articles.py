"""
Score Articles with BART Model
==============================
This script scores all fetched articles using the BART zero-shot classifier.
Run this ONCE after fetching articles. Takes ~10 minutes for 250 articles.

Usage:
    python scripts/score_articles.py

Input:  analysis/real_articles_dataset.json
Output: analysis/scored_articles_dataset.json
"""

import os
import sys
import json
import time
from pathlib import Path
from datetime import datetime

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from transformers import pipeline

def load_articles():
    """Load the fetched articles dataset."""
    input_path = Path(__file__).parent.parent / 'analysis' / 'real_articles_dataset.json'
    
    if not input_path.exists():
        print("ERROR: real_articles_dataset.json not found!")
        print("Run fetch_real_articles.py first.")
        return None
    
    with open(input_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    return data


def score_articles(articles, classifier):
    """Score all articles with BART zero-shot classification."""
    
    # Value dimensions to score
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    scored_articles = []
    total = len(articles)
    start_time = time.time()
    
    print(f"Scoring {total} articles...")
    print("=" * 60)
    
    for i, article in enumerate(articles):
        # Combine title and description for scoring
        text = f"{article['title']}. {article.get('description', '')}"
        
        # Truncate if too long (BART has token limits)
        if len(text) > 1000:
            text = text[:1000]
        
        try:
            # Get scores from BART
            result = classifier(text, value_labels, multi_label=True)
            
            # Create scores dictionary
            scores = {}
            for label, score in zip(result['labels'], result['scores']):
                scores[label] = round(score * 100, 2)  # Convert to percentage
            
            # Add scores to article
            scored_article = article.copy()
            scored_article['raw_scores'] = scores
            scored_articles.append(scored_article)
            
        except Exception as e:
            print(f"  Error scoring article {i+1}: {e}")
            # Add with zero scores on error
            scored_article = article.copy()
            scored_article['raw_scores'] = {label: 0.0 for label in value_labels}
            scored_articles.append(scored_article)
        
        # Progress update every 25 articles
        if (i + 1) % 25 == 0:
            elapsed = time.time() - start_time
            rate = (i + 1) / elapsed
            remaining = (total - i - 1) / rate if rate > 0 else 0
            print(f"  [{i+1}/{total}] {elapsed:.1f}s elapsed, ~{remaining:.1f}s remaining")
    
    elapsed = time.time() - start_time
    print("=" * 60)
    print(f"Scoring complete! {total} articles in {elapsed:.1f} seconds")
    print(f"Average: {elapsed/total:.2f} seconds per article")
    
    return scored_articles


def normalize_scores(scored_articles):
    """Apply min-max normalization per dimension."""
    
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    # Find min/max for each dimension
    min_scores = {label: 100 for label in value_labels}
    max_scores = {label: 0 for label in value_labels}
    
    for article in scored_articles:
        for label in value_labels:
            score = article['raw_scores'].get(label, 0)
            min_scores[label] = min(min_scores[label], score)
            max_scores[label] = max(max_scores[label], score)
    
    print("\nScore ranges (before normalization):")
    for label in value_labels:
        print(f"  {label}: {min_scores[label]:.1f}% - {max_scores[label]:.1f}%")
    
    # Apply normalization
    for article in scored_articles:
        article['normalized_scores'] = {}
        for label in value_labels:
            raw = article['raw_scores'].get(label, 0)
            range_val = max_scores[label] - min_scores[label]
            if range_val > 0:
                normalized = ((raw - min_scores[label]) / range_val) * 100
            else:
                normalized = 50  # Default if no range
            article['normalized_scores'][label] = round(normalized, 2)
    
    return scored_articles, min_scores, max_scores


def calculate_statistics(scored_articles):
    """Calculate overall statistics for the dataset."""
    
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    stats = {
        'raw': {},
        'normalized': {}
    }
    
    for score_type in ['raw_scores', 'normalized_scores']:
        key = 'raw' if score_type == 'raw_scores' else 'normalized'
        
        for label in value_labels:
            scores = [a[score_type][label] for a in scored_articles]
            stats[key][label] = {
                'mean': round(sum(scores) / len(scores), 2),
                'min': round(min(scores), 2),
                'max': round(max(scores), 2),
                'std': round((sum((x - sum(scores)/len(scores))**2 for x in scores) / len(scores))**0.5, 2)
            }
    
    return stats


def main():
    print("=" * 60)
    print("BART Article Scorer")
    print("=" * 60)
    print()
    
    # Load articles
    data = load_articles()
    if not data:
        return
    
    articles = data['articles']
    print(f"Loaded {len(articles)} articles")
    print()
    
    # Load BART model
    print("Loading BART model (facebook/bart-large-mnli)...")
    print("This may take a minute on first run...")
    load_start = time.time()
    
    classifier = pipeline(
        "zero-shot-classification",
        model="facebook/bart-large-mnli",
        device=-1  # CPU (use 0 for GPU if available)
    )
    
    print(f"Model loaded in {time.time() - load_start:.1f} seconds")
    print()
    
    # Score articles
    scored_articles = score_articles(articles, classifier)
    
    # Normalize scores
    scored_articles, min_scores, max_scores = normalize_scores(scored_articles)
    
    # Calculate statistics
    stats = calculate_statistics(scored_articles)
    
    print("\nStatistics (normalized scores):")
    for label, s in stats['normalized'].items():
        print(f"  {label}: mean={s['mean']:.1f}, std={s['std']:.1f}, range=[{s['min']:.1f}, {s['max']:.1f}]")
    
    # Save results
    output_path = Path(__file__).parent.parent / 'analysis' / 'scored_articles_dataset.json'
    
    output_data = {
        'metadata': {
            'scored_at': datetime.now().isoformat(),
            'total_articles': len(scored_articles),
            'model': 'facebook/bart-large-mnli',
            'value_dimensions': ["Optimistic", "Urgent", "Educational", "Controversial"],
            'original_source': data['metadata']
        },
        'normalization': {
            'min_scores': min_scores,
            'max_scores': max_scores
        },
        'statistics': stats,
        'articles': scored_articles
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"\nSaved scored dataset to: {output_path}")
    print()
    print("=" * 60)
    print("SUCCESS! You can now run all analysis scripts.")
    print("=" * 60)


if __name__ == "__main__":
    main()

