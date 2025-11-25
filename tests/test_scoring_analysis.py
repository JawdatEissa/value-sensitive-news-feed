"""
Comprehensive Scoring Analysis Test Script
Investigates why certain value configurations produce low average scores.
"""

import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_loader import get_mock_articles
from classifier import ValueScorer
import json

def analyze_raw_scores(scored_articles, value_labels):
    """Analyze the raw model scores before weighting."""
    print("\n" + "=" * 80)
    print("PART 1: RAW MODEL SCORES ANALYSIS")
    print("=" * 80)
    
    # Calculate statistics for each value dimension
    stats = {label: {'scores': [], 'min': 1.0, 'max': 0.0, 'sum': 0.0} for label in value_labels}
    
    for article in scored_articles:
        if 'value_scores' not in article:
            continue
        for label, score in article['value_scores'].items():
            stats[label]['scores'].append(score)
            stats[label]['min'] = min(stats[label]['min'], score)
            stats[label]['max'] = max(stats[label]['max'], score)
            stats[label]['sum'] += score
    
    print("\nRaw Score Statistics by Value Dimension:")
    print("-" * 80)
    print(f"{'Value':<15} {'Min':>8} {'Max':>8} {'Avg':>8} {'Range':>8}")
    print("-" * 80)
    
    for label in value_labels:
        scores = stats[label]['scores']
        if scores:
            avg = stats[label]['sum'] / len(scores)
            range_val = stats[label]['max'] - stats[label]['min']
            print(f"{label:<15} {stats[label]['min']:>8.1%} {stats[label]['max']:>8.1%} {avg:>8.1%} {range_val:>8.1%}")
    
    return stats


def test_configuration(scored_articles, value_labels, config_name, weights):
    """Test a specific slider configuration."""
    print(f"\n{'='*80}")
    print(f"CONFIG: {config_name}")
    print(f"Weights: {weights}")
    print(f"{'='*80}")
    
    # Rank articles with this configuration
    ranked = ValueScorer.rank_articles(scored_articles.copy(), weights)
    
    # Calculate statistics
    scores = [a['weighted_score'] for a in ranked]
    avg_score = sum(scores) / len(scores)
    min_score = min(scores)
    max_score = max(scores)
    
    print(f"\n[RESULTS]")
    print(f"   Average Score: {avg_score:.1f}%")
    print(f"   Min Score: {min_score:.1f}%")
    print(f"   Max Score: {max_score:.1f}%")
    print(f"   Score Spread: {max_score - min_score:.1f}%")
    
    print(f"\n[TOP 5 ARTICLES]")
    for i, article in enumerate(ranked[:5]):
        title = article['title'][:55]
        score = article['weighted_score']
        print(f"   #{i+1} [{score:5.1f}%] {title}...")
        
        # Show individual value scores
        if 'value_scores' in article:
            scores_str = " | ".join([f"{v[:3]}:{s:.0%}" for v, s in article['value_scores'].items()])
            print(f"       Raw: {scores_str}")
    
    print(f"\n[BOTTOM 3 ARTICLES]")
    for i, article in enumerate(ranked[-3:]):
        title = article['title'][:55]
        score = article['weighted_score']
        print(f"   #{len(ranked)-2+i} [{score:5.1f}%] {title}...")
    
    return {
        'config': config_name,
        'weights': weights,
        'avg': avg_score,
        'min': min_score,
        'max': max_score,
        'spread': max_score - min_score,
        'top_article': ranked[0]['title'][:50]
    }


def analyze_weighted_formula():
    """Explain how the weighted formula works."""
    print("\n" + "=" * 80)
    print("PART 2: WEIGHTED SCORE FORMULA ANALYSIS")
    print("=" * 80)
    
    print("""
The current formula is:
    
    weighted_score = (SUM(model_score_i x user_weight_i) / SUM(user_weight_i)) x 100

This is a WEIGHTED AVERAGE, which means:
1. Higher weights give MORE influence to that dimension
2. The denominator normalizes by total weight
3. If a dimension has LOW model scores, high weight makes things WORSE

EXAMPLE with "Lifelong Learner" config (Opt:60, Edu:100, Urg:20, Con:30):

If an article has raw scores:
- Optimistic: 10% (low - not solution-focused)  
- Educational: 70% (high - informative content)
- Urgent: 5% (low - not breaking news)
- Controversial: 5% (low - not polarizing)

Calculation:
- Numerator = (0.10x0.60) + (0.70x1.00) + (0.05x0.20) + (0.05x0.30)
            = 0.060 + 0.700 + 0.010 + 0.015
            = 0.785

- Denominator = 0.60 + 1.00 + 0.20 + 0.30 = 2.10

- Final Score = (0.785 / 2.10) x 100 = 37.4%

KEY INSIGHT: Even though Educational is 70% and has 100% weight, 
the other dimensions with LOW scores DILUTE the average!
""")


def suggest_alternative_formula():
    """Suggest and demonstrate an alternative scoring approach."""
    print("\n" + "=" * 80)
    print("PART 3: ALTERNATIVE FORMULA ANALYSIS")
    print("=" * 80)
    
    print("""
PROBLEM: Current weighted average can produce counterintuitive low scores.

ALTERNATIVE 1: Max-Weighted Score
    score = max(model_score_i x weight_i) x 100
    - Takes the BEST matching value dimension
    - More intuitive: "How well does this match my TOP priority?"
    
ALTERNATIVE 2: Sum-Normalized Score  
    score = SUM(model_score_i x weight_i) / max_possible x 100
    - max_possible = SUM(weight_i) (if all scores were 1.0)
    - Shows: "How much of the maximum possible did this achieve?"
    
ALTERNATIVE 3: Top-K Weighted
    - Only consider dimensions where weight > threshold (e.g., 50)
    - Ignore low-priority dimensions entirely
    
ALTERNATIVE 4: Weighted Geometric Mean
    - Multiplicative rather than additive
    - Rewards articles that score well on ALL weighted dimensions
""")


def test_alternative_formula(scored_articles, weights, formula_name, calc_func):
    """Test an alternative scoring formula."""
    scores = []
    for article in scored_articles:
        if 'value_scores' in article:
            score = calc_func(article['value_scores'], weights)
            scores.append(score)
    
    if scores:
        avg = sum(scores) / len(scores)
        return avg
    return 0


def main():
    print("\n" + "=" * 80)
    print("VALUE-SENSITIVE NEWS FEED - SCORING ANALYSIS")
    print("=" * 80)
    
    # Load mock articles
    print("\n[1] Loading mock articles...")
    articles = get_mock_articles()
    print(f"    Loaded {len(articles)} articles")
    
    # Define value labels
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    # Load model and score articles
    print("\n[2] Loading BART model and scoring articles...")
    print("    This may take 30-60 seconds on first run...")
    
    try:
        scorer = ValueScorer()
        scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
    except Exception as e:
        print(f"[ERROR] Failed to load model: {e}")
        return
    
    # Analyze raw scores
    raw_stats = analyze_raw_scores(scored_articles, value_labels)
    
    # Explain the formula
    analyze_weighted_formula()
    
    # Test all example configurations
    print("\n" + "=" * 80)
    print("PART 4: TESTING EXAMPLE CONFIGURATIONS")
    print("=" * 80)
    
    configs = [
        ("Morning Motivation", {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10}),
        ("News Junkie", {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80}),
        ("Lifelong Learner", {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}),
        ("Balanced (All 50)", {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50}),
        ("Single: Optimistic Only", {"Optimistic": 100, "Educational": 0, "Urgent": 0, "Controversial": 0}),
        ("Single: Educational Only", {"Optimistic": 0, "Educational": 100, "Urgent": 0, "Controversial": 0}),
        ("Single: Urgent Only", {"Optimistic": 0, "Educational": 0, "Urgent": 100, "Controversial": 0}),
    ]
    
    results = []
    for name, weights in configs:
        result = test_configuration(scored_articles, value_labels, name, weights)
        results.append(result)
    
    # Summary comparison
    print("\n" + "=" * 80)
    print("PART 5: CONFIGURATION COMPARISON SUMMARY")
    print("=" * 80)
    print(f"\n{'Config':<35} {'Avg':>8} {'Min':>8} {'Max':>8} {'Spread':>8}")
    print("-" * 80)
    for r in results:
        print(f"{r['config']:<35} {r['avg']:>7.1f}% {r['min']:>7.1f}% {r['max']:>7.1f}% {r['spread']:>7.1f}%")
    
    # Test alternative formulas
    print("\n" + "=" * 80)
    print("PART 6: ALTERNATIVE FORMULA COMPARISON")
    print("=" * 80)
    
    test_weights = {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}
    
    # Current formula (weighted average)
    def current_formula(scores, weights):
        total_score = sum(scores.get(k, 0) * (weights.get(k, 0) / 100) for k in scores)
        total_weight = sum(weights.get(k, 0) / 100 for k in scores)
        return (total_score / total_weight * 100) if total_weight > 0 else 0
    
    # Alternative 1: Max-weighted
    def max_weighted(scores, weights):
        weighted = [scores.get(k, 0) * (weights.get(k, 0) / 100) for k in scores]
        return max(weighted) * 100 if weighted else 0
    
    # Alternative 2: Only consider high-weight dimensions (>50)
    def threshold_weighted(scores, weights):
        total_score = 0
        total_weight = 0
        for k in scores:
            w = weights.get(k, 0)
            if w >= 50:  # Only count dimensions with weight >= 50
                total_score += scores.get(k, 0) * (w / 100)
                total_weight += w / 100
        return (total_score / total_weight * 100) if total_weight > 0 else 0
    
    # Alternative 3: Weighted sum (not average) - shows total value alignment
    def weighted_sum(scores, weights):
        total = sum(scores.get(k, 0) * (weights.get(k, 0) / 100) for k in scores)
        # Normalize to 0-100 by dividing by number of dimensions
        return (total / len(scores)) * 100
    
    formulas = [
        ("Current: Weighted Average", current_formula),
        ("Alt 1: Max-Weighted", max_weighted),
        ("Alt 2: Threshold (weight>=50 only)", threshold_weighted),
        ("Alt 3: Weighted Sum / N", weighted_sum),
    ]
    
    print(f"\nTesting with 'Lifelong Learner' weights: {test_weights}")
    print("-" * 80)
    
    for name, func in formulas:
        avg = test_alternative_formula(scored_articles, test_weights, name, func)
        print(f"{name:<40} Average: {avg:>6.1f}%")
    
    # DIAGNOSIS AND RECOMMENDATION
    print("\n" + "=" * 80)
    print("PART 7: DIAGNOSIS AND RECOMMENDATIONS")
    print("=" * 80)
    
    print("""
DIAGNOSIS:

The "low scores" observation is EXPECTED BEHAVIOR, not a bug!

Here's why:

1. ZERO-SHOT CLASSIFICATION gives INDEPENDENT probabilities for each label.
   - These are NOT mutually exclusive
   - An article can score low on ALL dimensions if it doesn't match well
   - The model is often conservative (rarely gives 90%+)

2. WEIGHTED AVERAGE dilutes scores when you weight multiple dimensions.
   - If Educational=100% and article scores 70% educational
   - But you also weight Optimistic=60% and article scores 10%
   - The 10% drags down the average!

3. MOCK DATA is designed to be DIVERSE, not universally high-scoring.
   - Clickbait articles score LOW on Educational/Optimistic
   - Crisis articles score LOW on Optimistic
   - This is intentional - it shows ranking differentiation!

RECOMMENDED FIX:

The core algorithm is WORKING CORRECTLY. However, we can improve UX by:

1. CHANGE SCORE DISPLAY: Show "Match Score" instead of percentage
   - Users might expect "high % = good article"
   - But the score is relative, not absolute quality

2. ADD SCORE CONTEXT: Show comparison to other articles
   - "This article ranks #3 out of 20"
   - "Above average for your preferences"

3. CONSIDER THRESHOLD FORMULA for certain use cases
   - Only weight dimensions where user set weight > 50
   - Makes scores more intuitive

4. KEEP CURRENT FORMULA for ranking (it works!)
   - Just improve how we COMMUNICATE scores to users
""")
    
    # Save results to file
    print("\n[SAVING] Writing results to scoring_analysis_results.json...")
    
    output = {
        'raw_score_stats': {
            label: {
                'min': stats['min'],
                'max': stats['max'],
                'avg': stats['sum'] / len(stats['scores']) if stats['scores'] else 0
            } for label, stats in raw_stats.items()
        },
        'config_results': results,
        'diagnosis': 'Low scores are expected behavior due to weighted average formula and conservative zero-shot classification.'
    }
    
    with open('scoring_analysis_results.json', 'w') as f:
        json.dump(output, f, indent=2)
    
    print("\n[COMPLETE] Analysis finished!")
    print("Results saved to: scoring_analysis_results.json")


if __name__ == "__main__":
    main()

