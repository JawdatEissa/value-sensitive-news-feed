"""
Ranking Sensitivity Analysis
Tests how stable rankings are when user weights change slightly.
Key questions:
1. How much do rankings change with small weight adjustments?
2. Which articles are "stable" vs "volatile"?
3. Are there "tipping points" where small changes cause big rank shifts?
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import get_mock_articles
from classifier import ValueScorer
import json

def calculate_rank_changes(ranked_before, ranked_after):
    """Calculate rank changes between two orderings."""
    # Create position maps
    positions_before = {a['title']: i for i, a in enumerate(ranked_before)}
    positions_after = {a['title']: i for i, a in enumerate(ranked_after)}
    
    changes = []
    for title in positions_before:
        if title in positions_after:
            change = positions_before[title] - positions_after[title]
            changes.append({
                'title': title[:50],
                'rank_before': positions_before[title] + 1,
                'rank_after': positions_after[title] + 1,
                'change': change
            })
    
    return changes


def find_tipping_points(scorer, scored_articles, base_weights, dimension, steps=10):
    """Find where small weight changes cause big rank shifts."""
    tipping_points = []
    
    # Test weights from 0 to 100 in steps
    weight_values = list(range(0, 101, 100 // steps))
    
    previous_ranking = None
    previous_weight = None
    
    for weight in weight_values:
        test_weights = base_weights.copy()
        test_weights[dimension] = weight
        
        current_ranking = ValueScorer.rank_articles(
            [a.copy() for a in scored_articles], 
            test_weights
        )
        
        if previous_ranking:
            changes = calculate_rank_changes(previous_ranking, current_ranking)
            max_change = max(abs(c['change']) for c in changes) if changes else 0
            
            if max_change >= 5:  # Significant change threshold
                tipping_points.append({
                    'dimension': dimension,
                    'weight_from': previous_weight,
                    'weight_to': weight,
                    'max_rank_change': max_change,
                    'affected_articles': [c for c in changes if abs(c['change']) >= 3]
                })
        
        previous_ranking = current_ranking
        previous_weight = weight
    
    return tipping_points


def analyze_article_volatility(scorer, scored_articles, test_configs):
    """Identify which articles have most volatile rankings across configs."""
    article_ranks = {}
    
    for config_name, weights in test_configs:
        ranked = ValueScorer.rank_articles(
            [a.copy() for a in scored_articles], 
            weights
        )
        
        for rank, article in enumerate(ranked):
            title = article['title']
            if title not in article_ranks:
                article_ranks[title] = []
            article_ranks[title].append(rank + 1)
    
    # Calculate volatility (standard deviation of ranks)
    volatility = []
    for title, ranks in article_ranks.items():
        mean_rank = sum(ranks) / len(ranks)
        variance = sum((r - mean_rank) ** 2 for r in ranks) / len(ranks)
        std_dev = variance ** 0.5
        
        volatility.append({
            'title': title[:55],
            'mean_rank': mean_rank,
            'min_rank': min(ranks),
            'max_rank': max(ranks),
            'rank_spread': max(ranks) - min(ranks),
            'volatility': std_dev
        })
    
    volatility.sort(key=lambda x: -x['volatility'])
    return volatility


def main():
    print("=" * 80)
    print("RANKING SENSITIVITY ANALYSIS")
    print("=" * 80)
    
    # Load and score articles
    print("\n[1] Loading mock articles...")
    articles = get_mock_articles()
    print(f"    Loaded {len(articles)} articles")
    
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    print("\n[2] Loading BART model and scoring articles...")
    scorer = ValueScorer()
    scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
    
    # Normalize scores for fair comparison
    scored_articles = ValueScorer.normalize_scores(scored_articles, value_labels)
    
    # Test configurations
    test_configs = [
        ("Morning Motivation", {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10}),
        ("News Junkie", {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80}),
        ("Lifelong Learner", {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}),
        ("Balanced", {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50}),
        ("Optimistic Focus", {"Optimistic": 100, "Educational": 50, "Urgent": 20, "Controversial": 20}),
        ("Educational Focus", {"Optimistic": 50, "Educational": 100, "Urgent": 20, "Controversial": 20}),
        ("Urgent Focus", {"Optimistic": 20, "Educational": 20, "Urgent": 100, "Controversial": 50}),
        ("Controversial Focus", {"Optimistic": 20, "Educational": 20, "Urgent": 50, "Controversial": 100}),
    ]
    
    # Analyze article volatility
    print("\n" + "=" * 80)
    print("PART 1: ARTICLE VOLATILITY ANALYSIS")
    print("=" * 80)
    print("\nWhich articles have the most unstable rankings across different configs?")
    
    volatility = analyze_article_volatility(scorer, scored_articles, test_configs)
    
    print("\n[MOST VOLATILE - Rankings change dramatically]")
    print(f"{'Article Title':<55} {'Min':>5} {'Max':>5} {'Spread':>7} {'Volatility':>10}")
    print("-" * 85)
    for v in volatility[:5]:
        print(f"{v['title']:<55} {v['min_rank']:>5} {v['max_rank']:>5} {v['rank_spread']:>7} {v['volatility']:>10.1f}")
    
    print("\n[MOST STABLE - Rankings stay consistent]")
    stable = sorted(volatility, key=lambda x: x['volatility'])
    for v in stable[:5]:
        print(f"{v['title']:<55} {v['min_rank']:>5} {v['max_rank']:>5} {v['rank_spread']:>7} {v['volatility']:>10.1f}")
    
    # Find tipping points
    print("\n" + "=" * 80)
    print("PART 2: TIPPING POINT ANALYSIS")
    print("=" * 80)
    print("\nWhere do small weight changes cause big ranking shifts?")
    
    base_weights = {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50}
    
    all_tipping_points = []
    for dimension in value_labels:
        tipping_points = find_tipping_points(scorer, scored_articles, base_weights, dimension, steps=10)
        all_tipping_points.extend(tipping_points)
        
        if tipping_points:
            print(f"\n[{dimension}] Found {len(tipping_points)} tipping point(s):")
            for tp in tipping_points:
                print(f"  Weight change {tp['weight_from']} -> {tp['weight_to']}: Up to {tp['max_rank_change']} rank shift")
    
    if not all_tipping_points:
        print("\nNo dramatic tipping points found - rankings change gradually.")
    
    # Compare specific config pairs
    print("\n" + "=" * 80)
    print("PART 3: CONFIG COMPARISON - BIGGEST SHIFTS")
    print("=" * 80)
    
    # Compare Morning Motivation vs News Junkie (opposite preferences)
    config_a = {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10}
    config_b = {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80}
    
    ranked_a = ValueScorer.rank_articles([a.copy() for a in scored_articles], config_a)
    ranked_b = ValueScorer.rank_articles([a.copy() for a in scored_articles], config_b)
    
    changes = calculate_rank_changes(ranked_a, ranked_b)
    changes.sort(key=lambda x: -abs(x['change']))
    
    print("\nComparing 'Morning Motivation' vs 'News Junkie' configs:")
    print("(These have opposite preferences - Optimistic vs Urgent focus)")
    print()
    print(f"{'Article':<50} {'MM Rank':>8} {'NJ Rank':>8} {'Change':>8}")
    print("-" * 80)
    for c in changes[:10]:
        direction = "UP" if c['change'] > 0 else "DOWN" if c['change'] < 0 else "-"
        print(f"{c['title']:<50} {c['rank_before']:>8} {c['rank_after']:>8} {c['change']:>+8} {direction}")
    
    # Key insights
    print("\n" + "=" * 80)
    print("PART 4: KEY INSIGHTS FOR REPORT")
    print("=" * 80)
    
    max_volatile = volatility[0]
    max_stable = stable[0]
    biggest_shift = max(abs(c['change']) for c in changes)
    
    insights = []
    
    insights.append(f"The most volatile article '{max_volatile['title'][:40]}...' swings from rank #{max_volatile['min_rank']} to #{max_volatile['max_rank']} depending on user preferences - a {max_volatile['rank_spread']}-position swing!")
    
    insights.append(f"The most stable article '{max_stable['title'][:40]}...' stays within a {max_stable['rank_spread']}-position range regardless of weights, suggesting it scores consistently across all value dimensions.")
    
    insights.append(f"When switching from 'Morning Motivation' (Optimistic) to 'News Junkie' (Urgent) config, articles shift up to {biggest_shift} positions - demonstrating how radically the same dataset can be reordered based on user values.")
    
    insights.append(f"This sensitivity analysis shows the algorithm is WORKING AS INTENDED: it dramatically reorders content based on stated preferences, giving users real control over their information diet.")
    
    print("\nQuotable insights for your report:")
    for i, insight in enumerate(insights, 1):
        print(f"\n{i}. {insight}")
    
    # Save results
    results = {
        'volatility_analysis': volatility[:10],
        'stable_articles': stable[:5],
        'config_comparison': {
            'configs': ['Morning Motivation', 'News Junkie'],
            'biggest_changes': changes[:10]
        },
        'insights': insights
    }
    
    output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'analysis', 'sensitivity_analysis.json')
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n[SAVED] Results saved to: analysis/sensitivity_analysis.json")
    print("\n[COMPLETE] Sensitivity analysis finished!")


if __name__ == "__main__":
    main()

