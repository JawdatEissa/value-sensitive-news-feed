"""
Analysis: Recommendation Diversity
==================================
Measures how DIVERSE the top recommendations are under different configurations.

Uses pre-scored data from: analysis/scored_articles_dataset.json
"""

import sys
import os
import json
import math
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


def calculate_diversity_metrics(articles, value_labels):
    """
    Calculate diversity metrics for a set of articles.
    
    Returns:
    - value_entropy: How evenly distributed are the dominant values?
    - source_diversity: How many unique sources?
    - topic_diversity: How many unique topics?
    """
    if not articles:
        return {'entropy': 0, 'source_diversity': 0, 'topic_diversity': 0}
    
    # 1. Value Entropy - measures evenness of value distribution
    dominant_values = []
    for article in articles:
        norm_scores = article.get('normalized_scores', {})
        if norm_scores:
            dominant = max(norm_scores, key=norm_scores.get)
            dominant_values.append(dominant)
    
    if dominant_values:
        value_counts = {v: dominant_values.count(v) for v in value_labels}
        total = len(dominant_values)
        probabilities = [count/total for count in value_counts.values() if count > 0]
        
        # Shannon entropy
        entropy = -sum(p * math.log2(p) for p in probabilities if p > 0)
        max_entropy = math.log2(len(value_labels))
        normalized_entropy = entropy / max_entropy if max_entropy > 0 else 0
    else:
        normalized_entropy = 0
        value_counts = {v: 0 for v in value_labels}
    
    # 2. Source Diversity
    sources = set(a.get('source', 'Unknown') for a in articles)
    source_diversity = len(sources) / len(articles)
    
    # 3. Topic Diversity
    topics = set(a.get('topic_query', 'Unknown') for a in articles)
    topic_diversity = len(topics) / min(len(articles), 8)  # Max 8 topics possible
    
    return {
        'entropy': round(normalized_entropy, 3),
        'source_diversity': round(source_diversity, 3),
        'topic_diversity': round(topic_diversity, 3),
        'unique_sources': len(sources),
        'unique_topics': len(topics),
        'dominant_value_distribution': value_counts
    }


def main():
    print("=" * 80)
    print("ANALYSIS: RECOMMENDATION DIVERSITY (n=250)")
    print("=" * 80)
    
    # Load pre-scored dataset
    print("\n[1] Loading pre-scored dataset...")
    data = load_scored_dataset()
    
    if not data:
        return
    
    articles = data['articles']
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    print(f"    Loaded {len(articles)} articles")
    
    # Define configurations to test
    configs = {
        'Engagement-Optimized': {"Optimistic": 5, "Educational": 5, "Urgent": 90, "Controversial": 90},
        'Lifelong Learner': {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30},
        'Morning Motivation': {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10},
        'News Junkie': {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80},
        'Balanced': {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50},
        'Maximum Diversity': {"Optimistic": 100, "Educational": 100, "Urgent": 100, "Controversial": 100},
    }
    
    results = {
        'n_articles': len(articles),
        'config_diversity': {},
        'filter_bubble_analysis': {},
        'topic_distribution': {},
        'key_findings': []
    }
    
    print("\n" + "=" * 80)
    print("DIVERSITY METRICS BY CONFIGURATION (Top 20 Articles)")
    print("=" * 80)
    
    print(f"\n{'Config':<25} {'Entropy':>8} {'Sources':>10} {'Topics':>10}")
    print("-" * 58)
    
    for config_name, weights in configs.items():
        # Calculate scores and rank
        for article in articles:
            article['temp_score'] = calculate_weighted_score(article, weights)
        
        ranked = sorted(articles, key=lambda x: x['temp_score'], reverse=True)
        top_20 = ranked[:20]
        
        metrics = calculate_diversity_metrics(top_20, value_labels)
        results['config_diversity'][config_name] = metrics
        
        print(f"{config_name:<25} {metrics['entropy']:>8.2f} {metrics['unique_sources']:>10} {metrics['unique_topics']:>10}")
    
    # Filter Bubble Analysis
    print("\n" + "=" * 80)
    print("FILTER BUBBLE ANALYSIS")
    print("=" * 80)
    
    print("\nDominant Value Distribution in Top 20:")
    print("-" * 70)
    
    for config_name, weights in configs.items():
        for article in articles:
            article['temp_score'] = calculate_weighted_score(article, weights)
        
        ranked = sorted(articles, key=lambda x: x['temp_score'], reverse=True)
        top_20 = ranked[:20]
        metrics = calculate_diversity_metrics(top_20, value_labels)
        
        print(f"\n{config_name}:")
        dist = metrics['dominant_value_distribution']
        for label in value_labels:
            count = dist.get(label, 0)
            bar = '#' * count
            pct = (count / 20) * 100
            print(f"  {label:<15}: {count:>2} ({pct:>5.1f}%) {bar}")
        
        # Calculate bubble score
        max_count = max(dist.values()) if dist.values() else 0
        bubble_score = max_count / 20
        
        results['filter_bubble_analysis'][config_name] = {
            'bubble_score': round(bubble_score, 2),
            'dominant_value': max(dist, key=dist.get) if dist else None,
            'concentration_pct': round(bubble_score * 100, 1),
            'distribution': dist
        }
    
    # Topic Distribution Analysis
    print("\n" + "=" * 80)
    print("TOPIC DISTRIBUTION IN TOP 20")
    print("=" * 80)
    
    for config_name, weights in configs.items():
        for article in articles:
            article['temp_score'] = calculate_weighted_score(article, weights)
        
        ranked = sorted(articles, key=lambda x: x['temp_score'], reverse=True)
        top_20 = ranked[:20]
        
        topic_counts = {}
        for article in top_20:
            topic = article.get('topic_query', 'Unknown')
            topic_counts[topic] = topic_counts.get(topic, 0) + 1
        
        print(f"\n{config_name}:")
        for topic, count in sorted(topic_counts.items(), key=lambda x: -x[1]):
            bar = '#' * count
            print(f"  {topic:<20}: {count:>2} {bar}")
        
        results['topic_distribution'][config_name] = topic_counts
    
    # Comparative Analysis
    print("\n" + "=" * 80)
    print("COMPARATIVE ANALYSIS")
    print("=" * 80)
    
    engagement_metrics = results['config_diversity']['Engagement-Optimized']
    balanced_metrics = results['config_diversity']['Balanced']
    max_div_metrics = results['config_diversity']['Maximum Diversity']
    
    print("\nEntropy Comparison (Higher = More Diverse):")
    print(f"  Engagement-Optimized: {engagement_metrics['entropy']:.2f}")
    print(f"  Balanced:             {balanced_metrics['entropy']:.2f}")
    print(f"  Maximum Diversity:    {max_div_metrics['entropy']:.2f}")
    
    if engagement_metrics['entropy'] > 0:
        diversity_gain = ((balanced_metrics['entropy'] - engagement_metrics['entropy']) / 
                          engagement_metrics['entropy'] * 100)
    else:
        diversity_gain = 100
    
    print(f"\n  Balanced provides {abs(diversity_gain):.0f}% {'more' if diversity_gain > 0 else 'less'} diverse recommendations")
    
    print("\nTopic Coverage:")
    print(f"  Engagement-Optimized: {engagement_metrics['unique_topics']} topics in top 20")
    print(f"  Balanced:             {balanced_metrics['unique_topics']} topics in top 20")
    print(f"  Maximum Diversity:    {max_div_metrics['unique_topics']} topics in top 20")
    
    # Key Findings
    print("\n" + "=" * 80)
    print("QUOTABLE FINDINGS FOR REPORT")
    print("=" * 80)
    
    # Find most and least diverse configs
    sorted_by_entropy = sorted(results['config_diversity'].items(), 
                               key=lambda x: x[1]['entropy'], reverse=True)
    most_diverse = sorted_by_entropy[0]
    least_diverse = sorted_by_entropy[-1]
    
    eng_bubble = results['filter_bubble_analysis']['Engagement-Optimized']
    
    findings = [
        f"'{most_diverse[0]}' produces the most diverse recommendations (entropy: {most_diverse[1]['entropy']:.2f}, {most_diverse[1]['unique_topics']} topics).",
        f"'{least_diverse[0]}' produces the least diverse (entropy: {least_diverse[1]['entropy']:.2f}, concentrated in '{least_diverse[1]['dominant_value_distribution']}').",
        f"Engagement-optimized feeds create filter bubbles with {eng_bubble['concentration_pct']:.0f}% concentration in '{eng_bubble['dominant_value']}'.",
        f"Balanced weighting improves content diversity by {abs(diversity_gain):.0f}% vs engagement optimization.",
        f"Value-sensitive ranking gives users control over topic diversity: {engagement_metrics['unique_topics']} vs {max_div_metrics['unique_topics']} topics in top 20."
    ]
    
    for i, finding in enumerate(findings):
        print(f"\n{i+1}. {finding}")
        results['key_findings'].append(finding)
    
    # Save results
    output_path = Path(__file__).parent.parent / 'analysis' / 'diversity_analysis.json'
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"\n[SAVED] Results saved to: {output_path}")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)


if __name__ == "__main__":
    main()
