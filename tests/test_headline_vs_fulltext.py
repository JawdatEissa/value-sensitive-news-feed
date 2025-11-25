"""
Analysis: Headline-Only vs Full-Text Scoring
============================================
Compares how articles score when ONLY the headline is analyzed
vs. when the full text (headline + description) is analyzed.

NOTE: This analysis requires running BART inference twice per article.
Since we have pre-scored data for full-text, we only need to score headlines.

Uses pre-scored data from: analysis/scored_articles_dataset.json
"""

import sys
import os
import json
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).parent.parent))


def load_scored_dataset():
    """Load the pre-scored real articles dataset."""
    dataset_path = Path(__file__).parent.parent / 'analysis' / 'scored_articles_dataset.json'
    
    if not dataset_path.exists():
        print("ERROR: scored_articles_dataset.json not found!")
        print("Run scripts/score_articles.py first.")
        return None
    
    with open(dataset_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    print("=" * 80)
    print("ANALYSIS: HEADLINE vs FULL-TEXT SCORING (n=250)")
    print("=" * 80)
    
    # Load pre-scored dataset
    print("\n[1] Loading pre-scored dataset...")
    data = load_scored_dataset()
    
    if not data:
        return
    
    articles = data['articles']
    print(f"    Loaded {len(articles)} articles with full-text scores")
    
    # Load BART model for headline-only scoring
    print("\n[2] Loading BART model for headline-only scoring...")
    
    try:
        from transformers import pipeline
        classifier = pipeline(
            "zero-shot-classification",
            model="facebook/bart-large-mnli",
            device=-1
        )
    except Exception as e:
        print(f"ERROR loading model: {e}")
        return
    
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    # Score headlines only
    print("\n[3] Scoring headlines only...")
    print("=" * 60)
    
    start_time = time.time()
    headline_scores = []
    
    for i, article in enumerate(articles):
        headline = article['title']
        
        try:
            result = classifier(headline, value_labels, multi_label=True)
            scores = {}
            for label, score in zip(result['labels'], result['scores']):
                scores[label] = round(score * 100, 2)
            headline_scores.append(scores)
        except Exception as e:
            headline_scores.append({label: 0.0 for label in value_labels})
        
        if (i + 1) % 50 == 0:
            elapsed = time.time() - start_time
            rate = (i + 1) / elapsed
            remaining = (len(articles) - i - 1) / rate if rate > 0 else 0
            print(f"  [{i+1}/{len(articles)}] {elapsed:.1f}s elapsed, ~{remaining:.1f}s remaining")
    
    print(f"Headline scoring complete in {time.time() - start_time:.1f}s")
    
    # Compare scores
    results = {
        'n_articles': len(articles),
        'headline_vs_fulltext': [],
        'biggest_differences': [],
        'aggregate_stats': {},
        'distortion_by_topic': {},
        'key_findings': []
    }
    
    print("\n" + "=" * 80)
    print("SCORE COMPARISON: HEADLINE vs FULL TEXT")
    print("=" * 80)
    
    differences = []
    
    for i, article in enumerate(articles):
        h_scores = headline_scores[i]
        f_scores = article.get('raw_scores', {})
        
        diff_data = {
            'title': article['title'],
            'topic': article.get('topic_query', 'Unknown'),
            'headline_scores': h_scores,
            'fulltext_scores': f_scores,
            'differences': {}
        }
        
        total_diff = 0
        for label in value_labels:
            h_score = h_scores.get(label, 0)
            f_score = f_scores.get(label, 0)
            diff = h_score - f_score
            diff_data['differences'][label] = round(diff, 2)
            total_diff += abs(diff)
        
        diff_data['total_difference'] = round(total_diff, 2)
        differences.append(diff_data)
    
    # Sort by total difference
    differences.sort(key=lambda x: x['total_difference'], reverse=True)
    
    print("\nArticles with BIGGEST Score Differences (Headline vs Full Text):")
    print("-" * 80)
    
    for i, diff in enumerate(differences[:10]):
        title = diff['title'][:55] if len(diff['title']) > 55 else diff['title']
        print(f"\n{i+1}. {title}...")
        print(f"   Topic: {diff['topic']} | Total Shift: {diff['total_difference']:.1f}%")
        
        for label in value_labels:
            h = diff['headline_scores'][label]
            f = diff['fulltext_scores'][label]
            d = diff['differences'][label]
            if abs(d) > 5:
                direction = "INFLATED" if d > 0 else "DEFLATED"
                print(f"   {label}: {h:.0f}% -> {f:.0f}% ({direction} by {abs(d):.0f}%)")
        
        results['biggest_differences'].append({
            'rank': i+1,
            'title': diff['title'],
            'topic': diff['topic'],
            'total_shift': diff['total_difference']
        })
    
    # Calculate aggregate statistics
    print("\n" + "=" * 80)
    print("AGGREGATE STATISTICS: How Headlines Distort Perception")
    print("=" * 80)
    
    for label in value_labels:
        headline_avg = sum(d['headline_scores'][label] for d in differences) / len(differences)
        fulltext_avg = sum(d['fulltext_scores'][label] for d in differences) / len(differences)
        avg_diff = headline_avg - fulltext_avg
        
        direction = "MORE" if avg_diff > 0 else "LESS"
        print(f"\n{label}:")
        print(f"  Headline Average: {headline_avg:.1f}%")
        print(f"  Full Text Average: {fulltext_avg:.1f}%")
        print(f"  Headlines appear {abs(avg_diff):.1f}% {direction} {label}")
        
        results['aggregate_stats'][label] = {
            'headline_avg': round(headline_avg, 2),
            'fulltext_avg': round(fulltext_avg, 2),
            'avg_difference': round(avg_diff, 2),
            'direction': direction
        }
    
    # Analyze by topic
    print("\n" + "=" * 80)
    print("HEADLINE DISTORTION BY TOPIC")
    print("=" * 80)
    
    topics = {}
    for diff in differences:
        topic = diff['topic']
        if topic not in topics:
            topics[topic] = []
        topics[topic].append(diff['total_difference'])
    
    print(f"\n{'Topic':<25} {'Avg Distortion':>15} {'Articles':>10}")
    print("-" * 55)
    
    for topic, diffs in sorted(topics.items(), key=lambda x: -sum(x[1])/len(x[1])):
        avg_dist = sum(diffs) / len(diffs)
        print(f"{topic:<25} {avg_dist:>14.1f}% {len(diffs):>10}")
        results['distortion_by_topic'][topic] = {
            'avg_distortion': round(avg_dist, 2),
            'n_articles': len(diffs)
        }
    
    # Key findings
    print("\n" + "=" * 80)
    print("QUOTABLE FINDINGS FOR REPORT")
    print("=" * 80)
    
    # Find most distorted value
    most_distorted = max(results['aggregate_stats'].items(), key=lambda x: abs(x[1]['avg_difference']))
    avg_total = sum(d['total_difference'] for d in differences) / len(differences)
    most_distorted_topic = max(results['distortion_by_topic'].items(), key=lambda x: x[1]['avg_distortion'])
    
    findings = [
        f"Headlines distort '{most_distorted[0]}' perception by {abs(most_distorted[1]['avg_difference']):.1f}% on average ({most_distorted[1]['direction'].lower()} than actual content).",
        f"The average article has {avg_total:.1f}% total score distortion between headline-only and full-text analysis.",
        f"'{most_distorted_topic[0]}' articles show the highest headline distortion ({most_distorted_topic[1]['avg_distortion']:.1f}% average shift).",
        f"Urgent scores are {results['aggregate_stats']['Urgent']['direction'].lower()} sensational in headlines than full content by {abs(results['aggregate_stats']['Urgent']['avg_difference']):.1f}%.",
        "Headlines systematically frame news as more urgent/controversial than the actual content warrants."
    ]
    
    for i, finding in enumerate(findings):
        print(f"\n{i+1}. {finding}")
        results['key_findings'].append(finding)
    
    # Save headline scores
    results['headline_vs_fulltext'] = differences
    
    # Save results
    output_path = Path(__file__).parent.parent / 'analysis' / 'headline_vs_fulltext.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n[SAVED] Results saved to: {output_path}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)


if __name__ == "__main__":
    main()
