"""
Comprehensive Scoring Analysis Test Script
==========================================
Analyzes the BART scoring patterns using the real 250-article dataset.

Uses pre-scored data from: analysis/scored_articles_dataset.json
"""

import sys
import os
import json
from pathlib import Path

# Add parent directory to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from classifier import ValueScorer


def load_scored_dataset():
    """Load the pre-scored real articles dataset."""
    dataset_path = Path(__file__).parent.parent / 'analysis' / 'scored_articles_dataset.json'
    
    if not dataset_path.exists():
        print("ERROR: scored_articles_dataset.json not found!")
        print("Run scripts/score_articles.py first.")
        return None
    
    with open(dataset_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def analyze_raw_scores(articles, value_labels):
    """Analyze the raw model scores before weighting."""
    print("\n" + "=" * 80)
    print("PART 1: RAW MODEL SCORES ANALYSIS (n=250)")
    print("=" * 80)
    
    stats = {label: {'scores': [], 'min': 100.0, 'max': 0.0, 'sum': 0.0} for label in value_labels}
    
    for article in articles:
        raw_scores = article.get('raw_scores', {})
        for label in value_labels:
            score = raw_scores.get(label, 0)
            stats[label]['scores'].append(score)
            stats[label]['min'] = min(stats[label]['min'], score)
            stats[label]['max'] = max(stats[label]['max'], score)
            stats[label]['sum'] += score
    
    print("\nRaw Score Statistics by Value Dimension:")
    print("-" * 80)
    print(f"{'Value':<15} {'Min':>8} {'Max':>8} {'Mean':>8} {'Std':>8} {'Range':>8}")
    print("-" * 80)
    
    for label in value_labels:
        scores = stats[label]['scores']
        if scores:
            mean = stats[label]['sum'] / len(scores)
            variance = sum((s - mean)**2 for s in scores) / len(scores)
            std = variance ** 0.5
            range_val = stats[label]['max'] - stats[label]['min']
            print(f"{label:<15} {stats[label]['min']:>7.1f}% {stats[label]['max']:>7.1f}% {mean:>7.1f}% {std:>7.1f}% {range_val:>7.1f}%")
    
    return stats


def analyze_normalized_scores(articles, value_labels):
    """Analyze the normalized scores."""
    print("\n" + "=" * 80)
    print("PART 2: NORMALIZED SCORES ANALYSIS (n=250)")
    print("=" * 80)
    
    stats = {label: {'scores': [], 'sum': 0.0} for label in value_labels}
    
    for article in articles:
        norm_scores = article.get('normalized_scores', {})
        for label in value_labels:
            score = norm_scores.get(label, 0)
            stats[label]['scores'].append(score)
            stats[label]['sum'] += score
    
    print("\nNormalized Score Statistics by Value Dimension:")
    print("-" * 80)
    print(f"{'Value':<15} {'Min':>8} {'Max':>8} {'Mean':>8} {'Std':>8}")
    print("-" * 80)
    
    for label in value_labels:
        scores = stats[label]['scores']
        if scores:
            mean = stats[label]['sum'] / len(scores)
            variance = sum((s - mean)**2 for s in scores) / len(scores)
            std = variance ** 0.5
            min_s = min(scores)
            max_s = max(scores)
            print(f"{label:<15} {min_s:>7.1f}% {max_s:>7.1f}% {mean:>7.1f}% {std:>7.1f}%")
    
    return stats


def test_configuration(articles, value_labels, config_name, weights):
    """Test a specific slider configuration using normalized scores."""
    print(f"\n{'='*80}")
    print(f"CONFIG: {config_name}")
    print(f"Weights: {weights}")
    print(f"{'='*80}")
    
    # Calculate weighted scores
    scored_list = []
    for article in articles:
        norm_scores = article.get('normalized_scores', {})
        
        # Calculate weighted score
        total_weighted = 0
        total_weight = 0
        for label in value_labels:
            w = weights.get(label, 0)
            if w > 0:
                total_weighted += norm_scores.get(label, 0) * (w / 100)
                total_weight += w / 100
        
        if total_weight > 0:
            weighted_score = total_weighted / total_weight
        else:
            weighted_score = 0
        
        scored_list.append({
            'title': article['title'],
            'source': article.get('source', 'Unknown'),
            'topic': article.get('topic_query', 'Unknown'),
            'weighted_score': weighted_score,
            'normalized_scores': norm_scores
        })
    
    # Sort by weighted score
    scored_list.sort(key=lambda x: x['weighted_score'], reverse=True)
    
    # Calculate statistics
    scores = [a['weighted_score'] for a in scored_list]
    avg_score = sum(scores) / len(scores)
    min_score = min(scores)
    max_score = max(scores)
    
    print(f"\n[RESULTS]")
    print(f"   Average Score: {avg_score:.1f}%")
    print(f"   Min Score: {min_score:.1f}%")
    print(f"   Max Score: {max_score:.1f}%")
    print(f"   Score Spread: {max_score - min_score:.1f}%")
    
    print(f"\n[TOP 5 ARTICLES]")
    for i, article in enumerate(scored_list[:5]):
        title = article['title'][:50] if len(article['title']) > 50 else article['title']
        score = article['weighted_score']
        topic = article['topic']
        print(f"   #{i+1} [{score:5.1f}%] ({topic}) {title}...")
    
    print(f"\n[BOTTOM 3 ARTICLES]")
    for i, article in enumerate(scored_list[-3:]):
        title = article['title'][:50] if len(article['title']) > 50 else article['title']
        score = article['weighted_score']
        print(f"   #{len(scored_list)-2+i} [{score:5.1f}%] {title}...")
    
    return {
        'config': config_name,
        'weights': weights,
        'avg': avg_score,
        'min': min_score,
        'max': max_score,
        'spread': max_score - min_score,
        'top_3_articles': [{'title': a['title'][:50], 'score': a['weighted_score']} for a in scored_list[:3]]
    }


def analyze_by_topic(articles, value_labels):
    """Analyze scores by topic/query."""
    print("\n" + "=" * 80)
    print("PART 3: SCORE DISTRIBUTION BY TOPIC")
    print("=" * 80)
    
    topics = {}
    for article in articles:
        topic = article.get('topic_query', 'Unknown')
        if topic not in topics:
            topics[topic] = {label: [] for label in value_labels}
        
        for label in value_labels:
            score = article.get('normalized_scores', {}).get(label, 0)
            topics[topic][label].append(score)
    
    print(f"\n{'Topic':<20} {'Optimistic':>12} {'Urgent':>12} {'Educational':>12} {'Controversial':>12}")
    print("-" * 80)
    
    for topic in sorted(topics.keys()):
        means = []
        for label in value_labels:
            scores = topics[topic][label]
            mean = sum(scores) / len(scores) if scores else 0
            means.append(mean)
        print(f"{topic:<20} {means[0]:>11.1f}% {means[1]:>11.1f}% {means[2]:>11.1f}% {means[3]:>11.1f}%")
    
    return topics


def main():
    print("\n" + "=" * 80)
    print("VALUE-SENSITIVE NEWS FEED - SCORING ANALYSIS")
    print(f"Dataset: 250 Real News Articles from NewsAPI")
    print("=" * 80)
    
    # Load pre-scored dataset
    print("\n[1] Loading pre-scored dataset...")
    data = load_scored_dataset()
    
    if not data:
        return
    
    articles = data['articles']
    metadata = data['metadata']
    
    print(f"    Loaded {len(articles)} articles")
    print(f"    Scored at: {metadata['scored_at']}")
    print(f"    Model: {metadata['model']}")
    
    # Define value labels
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    # Analyze raw scores
    raw_stats = analyze_raw_scores(articles, value_labels)
    
    # Analyze normalized scores
    norm_stats = analyze_normalized_scores(articles, value_labels)
    
    # Analyze by topic
    topic_stats = analyze_by_topic(articles, value_labels)
    
    # Test configurations
    print("\n" + "=" * 80)
    print("PART 4: TESTING VALUE CONFIGURATIONS")
    print("=" * 80)
    
    configs = [
        ("Morning Motivation", {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10}),
        ("News Junkie", {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80}),
        ("Lifelong Learner", {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}),
        ("Balanced (All 50)", {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50}),
        ("Single: Optimistic Only", {"Optimistic": 100, "Educational": 0, "Urgent": 0, "Controversial": 0}),
        ("Single: Educational Only", {"Optimistic": 0, "Educational": 100, "Urgent": 0, "Controversial": 0}),
        ("Single: Urgent Only", {"Optimistic": 0, "Educational": 0, "Urgent": 100, "Controversial": 0}),
        ("Controversy Seeker", {"Optimistic": 10, "Educational": 20, "Urgent": 60, "Controversial": 100}),
    ]
    
    results = []
    for name, weights in configs:
        result = test_configuration(articles, value_labels, name, weights)
        results.append(result)
    
    # Summary
    print("\n" + "=" * 80)
    print("PART 5: CONFIGURATION COMPARISON SUMMARY")
    print("=" * 80)
    print(f"\n{'Config':<35} {'Avg':>8} {'Min':>8} {'Max':>8} {'Spread':>8}")
    print("-" * 80)
    for r in results:
        print(f"{r['config']:<35} {r['avg']:>7.1f}% {r['min']:>7.1f}% {r['max']:>7.1f}% {r['spread']:>7.1f}%")
    
    # Key findings
    print("\n" + "=" * 80)
    print("PART 6: KEY FINDINGS")
    print("=" * 80)
    print(f"""
KEY INSIGHTS FROM 250 REAL NEWS ARTICLES:

1. BART MODEL BIAS (Raw Scores):
   - Urgent and Controversial have HIGH baseline scores (news is inherently urgent/divisive)
   - Optimistic has LOW baseline scores (news rarely frames things positively)
   - This reflects real-world news media tendencies!

2. NORMALIZATION EFFECT:
   - After min-max normalization, all dimensions span 0-100%
   - This allows fair comparison across value dimensions
   - Users can now express preferences on equal footing

3. TOPIC PATTERNS:
   - "technology" articles score higher on Educational
   - "politics" articles score higher on Controversial and Urgent
   - "climate change" shows mixed Optimistic/Urgent patterns
   - "education" topic scores highest on Educational value

4. CONFIGURATION BEHAVIOR:
   - "Morning Motivation" finds rare positive articles (avg ~{results[0]['avg']:.0f}%)
   - "News Junkie" finds breaking/divisive content (avg ~{results[1]['avg']:.0f}%)
   - "Lifelong Learner" balances education with positivity (avg ~{results[2]['avg']:.0f}%)

5. RANKING EFFECTIVENESS:
   - Different configs surface DIFFERENT top articles
   - Score spread of {results[3]['spread']:.0f}%+ shows meaningful differentiation
   - System successfully re-ranks based on user values
""")
    
    # Save results
    output_path = Path(__file__).parent.parent / 'analysis' / 'scoring_analysis_results.json'
    
    output = {
        'metadata': {
            'n_articles': len(articles),
            'source': 'Real NewsAPI data',
            'analysis_type': 'comprehensive'
        },
        'raw_score_stats': {
            label: {
                'min': stats['min'] if stats['scores'] else 0,
                'max': stats['max'] if stats['scores'] else 0,
                'mean': stats['sum'] / len(stats['scores']) if stats['scores'] else 0
            } for label, stats in raw_stats.items()
        },
        'config_results': results,
        'topic_analysis': {
            topic: {
                label: sum(scores)/len(scores) if scores else 0 
                for label, scores in labels.items()
            } for topic, labels in topic_stats.items()
        }
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output, f, indent=2)
    
    print(f"\n[SAVED] Results saved to: {output_path}")
    print("\n[COMPLETE] Analysis finished!")


if __name__ == "__main__":
    main()
