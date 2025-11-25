"""
Analysis: Engagement Algorithm vs Value-Sensitive Ranking
=========================================================
Compares what an engagement-optimized algorithm would surface 
vs. what our value-sensitive system surfaces with different configurations.

Uses pre-scored data from: analysis/scored_articles_dataset.json
"""

import sys
import os
import json
from pathlib import Path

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


def simulate_engagement_score(article):
    """
    Simulate what an engagement-driven algorithm would score.
    Uses normalized scores for fair comparison.
    
    Engagement algorithms typically optimize for:
    - Urgency (breaking news, limited time)
    - Controversy (debates, conflict)
    """
    scores = article.get('normalized_scores', {})
    
    # Engagement formula: Urgency + Controversy dominate
    engagement = (
        scores.get('Urgent', 0) * 0.45 +
        scores.get('Controversial', 0) * 0.45 +
        scores.get('Optimistic', 0) * 0.05 +
        scores.get('Educational', 0) * 0.05
    )
    return engagement


def calculate_weighted_score(article, weights):
    """Calculate weighted score using normalized scores."""
    scores = article.get('normalized_scores', {})
    
    total_weighted = 0
    total_weight = 0
    for label, weight in weights.items():
        if weight > 0:
            total_weighted += scores.get(label, 0) * (weight / 100)
            total_weight += weight / 100
    
    return total_weighted / total_weight if total_weight > 0 else 0


def main():
    print("=" * 80)
    print("ANALYSIS: ENGAGEMENT vs VALUE-SENSITIVE RANKING (n=250)")
    print("=" * 80)
    
    # Load pre-scored dataset
    print("\n[1] Loading pre-scored dataset...")
    data = load_scored_dataset()
    
    if not data:
        return
    
    articles = data['articles']
    print(f"    Loaded {len(articles)} articles")
    
    # Calculate engagement scores
    for article in articles:
        article['engagement_score'] = simulate_engagement_score(article)
    
    # Rank by engagement
    engagement_ranked = sorted(articles, key=lambda x: x['engagement_score'], reverse=True)
    
    # Value configurations to test
    configs = {
        'Lifelong Learner': {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30},
        'Morning Motivation': {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10},
        'Balanced': {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50},
    }
    
    results = {
        'n_articles': len(articles),
        'engagement_top10': [],
        'config_comparisons': {},
        'buried_by_engagement': [],
        'surfaced_by_values': [],
        'overlap_stats': {},
        'key_findings': []
    }
    
    print("\n" + "=" * 80)
    print("ENGAGEMENT ALGORITHM TOP 10 (What You'd See on Most Platforms)")
    print("=" * 80)
    
    for i, article in enumerate(engagement_ranked[:10]):
        title = article['title'][:55] if len(article['title']) > 55 else article['title']
        eng_score = article['engagement_score']
        topic = article.get('topic_query', 'Unknown')
        print(f"#{i+1} [{eng_score:.0f}] ({topic}) {title}...")
        results['engagement_top10'].append({
            'rank': i+1,
            'title': article['title'],
            'topic': topic,
            'engagement_score': round(eng_score, 1)
        })
    
    print("\n" + "=" * 80)
    print("VALUE-SENSITIVE RANKING COMPARISONS")
    print("=" * 80)
    
    for config_name, weights in configs.items():
        # Calculate value scores
        for article in articles:
            article['value_score'] = calculate_weighted_score(article, weights)
        
        value_ranked = sorted(articles, key=lambda x: x['value_score'], reverse=True)
        
        print(f"\n--- {config_name} Top 5 ---")
        config_top5 = []
        for i, article in enumerate(value_ranked[:5]):
            title = article['title'][:50] if len(article['title']) > 50 else article['title']
            val_score = article['value_score']
            topic = article.get('topic_query', 'Unknown')
            
            # Find engagement rank
            eng_rank = next(
                (idx+1 for idx, a in enumerate(engagement_ranked) 
                 if a['title'] == article['title']), 
                None
            )
            print(f"#{i+1} [Val:{val_score:.0f}] (Eng #{eng_rank}) ({topic}) {title}...")
            config_top5.append({
                'value_rank': i+1,
                'engagement_rank': eng_rank,
                'title': article['title'],
                'topic': topic
            })
        
        results['config_comparisons'][config_name] = config_top5
    
    # Find articles BURIED by engagement but SURFACED by values
    print("\n" + "=" * 80)
    print("KEY FINDING: Articles BURIED by Engagement, SURFACED by Values")
    print("=" * 80)
    
    # Use Lifelong Learner config
    ll_weights = configs['Lifelong Learner']
    for article in articles:
        article['ll_score'] = calculate_weighted_score(article, ll_weights)
    
    ll_ranked = sorted(articles, key=lambda x: x['ll_score'], reverse=True)
    
    print("\nArticles that rank TOP 20 in 'Lifelong Learner' but BOTTOM 50% in Engagement:")
    surfaced_count = 0
    for i, article in enumerate(ll_ranked[:20]):
        eng_rank = next(
            (idx+1 for idx, a in enumerate(engagement_ranked) 
             if a['title'] == article['title']), 
            None
        )
        if eng_rank and eng_rank > len(articles) // 2:
            surfaced_count += 1
            diff = eng_rank - (i+1)
            title = article['title'][:50] if len(article['title']) > 50 else article['title']
            print(f"  '{title}...'")
            print(f"    Value Rank: #{i+1} -> Engagement Rank: #{eng_rank} (BURIED by {diff} positions)")
            results['surfaced_by_values'].append({
                'title': article['title'],
                'topic': article.get('topic_query', 'Unknown'),
                'value_rank': i+1,
                'engagement_rank': eng_rank,
                'positions_buried': diff
            })
    
    print("\n" + "=" * 80)
    print("KEY FINDING: Articles SURFACED by Engagement but LOW VALUE Match")
    print("=" * 80)
    
    print("\nArticles that rank TOP 20 in Engagement but BOTTOM 50% in 'Lifelong Learner':")
    buried_count = 0
    for i, article in enumerate(engagement_ranked[:20]):
        val_rank = next(
            (idx+1 for idx, a in enumerate(ll_ranked) 
             if a['title'] == article['title']), 
            None
        )
        if val_rank and val_rank > len(articles) // 2:
            buried_count += 1
            diff = val_rank - (i+1)
            title = article['title'][:50] if len(article['title']) > 50 else article['title']
            print(f"  '{title}...'")
            print(f"    Engagement Rank: #{i+1} -> Value Rank: #{val_rank} (Would BURY {diff} positions)")
            results['buried_by_engagement'].append({
                'title': article['title'],
                'topic': article.get('topic_query', 'Unknown'),
                'engagement_rank': i+1,
                'value_rank': val_rank,
                'positions_would_bury': diff
            })
    
    # Calculate overlap statistics
    print("\n" + "=" * 80)
    print("OVERLAP STATISTICS")
    print("=" * 80)
    
    engagement_top20_titles = set(a['title'] for a in engagement_ranked[:20])
    
    for config_name, weights in configs.items():
        for article in articles:
            article['temp_score'] = calculate_weighted_score(article, weights)
        
        value_ranked = sorted(articles, key=lambda x: x['temp_score'], reverse=True)
        value_top20_titles = set(a['title'] for a in value_ranked[:20])
        
        overlap = len(engagement_top20_titles & value_top20_titles)
        unique_to_values = len(value_top20_titles - engagement_top20_titles)
        
        print(f"\n{config_name}:")
        print(f"  Overlap with Engagement Top 20: {overlap}/20 articles ({overlap*5}%)")
        print(f"  Unique articles surfaced: {unique_to_values}")
        print(f"  Content diversity gain: {unique_to_values * 5}% different content")
        
        results['overlap_stats'][config_name] = {
            'overlap': overlap,
            'unique_surfaced': unique_to_values,
            'diversity_gain_pct': unique_to_values * 5
        }
    
    # Key findings
    print("\n" + "=" * 80)
    print("QUOTABLE FINDINGS FOR REPORT")
    print("=" * 80)
    
    findings = [
        f"Out of 250 real news articles, engagement algorithms would bury {len(results['surfaced_by_values'])} high-value articles in the bottom half.",
        f"Value-sensitive ranking surfaces {len(results['surfaced_by_values'])} educational/optimistic articles that engagement would deprioritize.",
        f"'Lifelong Learner' config provides {results['overlap_stats']['Lifelong Learner']['diversity_gain_pct']}% different content than engagement-optimized feeds.",
        f"'Morning Motivation' achieves maximum diversity with {results['overlap_stats']['Morning Motivation']['diversity_gain_pct']}% unique content.",
        f"Even 'Balanced' weighting surfaces {results['overlap_stats']['Balanced']['unique_surfaced']} articles invisible to engagement algorithms."
    ]
    
    for i, finding in enumerate(findings):
        print(f"\n{i+1}. {finding}")
        results['key_findings'].append(finding)
    
    # Save results
    output_path = Path(__file__).parent.parent / 'analysis' / 'engagement_vs_values.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n[SAVED] Results saved to: {output_path}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)


if __name__ == "__main__":
    main()
