"""
Value Correlation Analysis
Analyzes relationships between value dimensions to understand:
1. Which values tend to co-occur (positive correlation)
2. Which values are mutually exclusive (negative correlation)
3. How balanced the value space coverage is
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import get_mock_articles
from classifier import ValueScorer
import json

def calculate_correlation(scores_a, scores_b):
    """Calculate Pearson correlation coefficient between two score lists."""
    n = len(scores_a)
    if n == 0:
        return 0
    
    mean_a = sum(scores_a) / n
    mean_b = sum(scores_b) / n
    
    numerator = sum((a - mean_a) * (b - mean_b) for a, b in zip(scores_a, scores_b))
    
    std_a = (sum((a - mean_a) ** 2 for a in scores_a) / n) ** 0.5
    std_b = (sum((b - mean_b) ** 2 for b in scores_b) / n) ** 0.5
    
    if std_a == 0 or std_b == 0:
        return 0
    
    return numerator / (n * std_a * std_b)


def analyze_extremes(scored_articles, value_labels):
    """Find articles that score extremely high or low on each dimension."""
    extremes = {}
    
    for label in value_labels:
        scores_with_articles = [
            (a['value_scores'][label], a['title'][:60])
            for a in scored_articles if 'value_scores' in a
        ]
        scores_with_articles.sort(key=lambda x: x[0], reverse=True)
        
        extremes[label] = {
            'highest': scores_with_articles[:3],
            'lowest': scores_with_articles[-3:]
        }
    
    return extremes


def analyze_value_distribution(scored_articles, value_labels):
    """Analyze how articles are distributed across value space."""
    # Categorize each article by its dominant value
    dominant_counts = {label: 0 for label in value_labels}
    balanced_count = 0
    
    for article in scored_articles:
        if 'value_scores' not in article:
            continue
        
        scores = article['value_scores']
        max_score = max(scores.values())
        min_score = min(scores.values())
        
        # Check if balanced (no dominant value)
        if max_score - min_score < 0.3:  # Less than 30% spread
            balanced_count += 1
        else:
            # Find dominant value
            dominant = max(scores, key=scores.get)
            dominant_counts[dominant] += 1
    
    return {
        'dominant_value_distribution': dominant_counts,
        'balanced_articles': balanced_count,
        'total_articles': len(scored_articles)
    }


def main():
    print("=" * 80)
    print("VALUE CORRELATION & DISTRIBUTION ANALYSIS")
    print("=" * 80)
    
    # Load and score articles
    print("\n[1] Loading mock articles...")
    articles = get_mock_articles()
    print(f"    Loaded {len(articles)} articles")
    
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    print("\n[2] Loading BART model and scoring articles...")
    scorer = ValueScorer()
    scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
    
    # Extract scores for correlation analysis
    scores_by_value = {label: [] for label in value_labels}
    for article in scored_articles:
        if 'value_scores' in article:
            for label in value_labels:
                scores_by_value[label].append(article['value_scores'][label])
    
    # Calculate correlation matrix
    print("\n" + "=" * 80)
    print("PART 1: VALUE CORRELATION MATRIX")
    print("=" * 80)
    print("\nCorrelation between value dimensions:")
    print("(+1 = always together, -1 = mutually exclusive, 0 = independent)")
    print()
    
    # Header
    print(f"{'':15}", end="")
    for label in value_labels:
        print(f"{label[:10]:>12}", end="")
    print()
    print("-" * 63)
    
    correlations = {}
    for label_a in value_labels:
        print(f"{label_a[:15]:<15}", end="")
        for label_b in value_labels:
            corr = calculate_correlation(scores_by_value[label_a], scores_by_value[label_b])
            correlations[f"{label_a}-{label_b}"] = corr
            
            # Color-code interpretation
            if label_a == label_b:
                marker = " "
            elif corr > 0.5:
                marker = "+"  # Strong positive
            elif corr < -0.3:
                marker = "-"  # Negative
            else:
                marker = " "
            
            print(f"{corr:>11.2f}{marker}", end="")
        print()
    
    # Key findings
    print("\n[KEY CORRELATIONS]")
    strong_positive = [(k, v) for k, v in correlations.items() if v > 0.3 and "-" in k and k.split("-")[0] != k.split("-")[1]]
    negative = [(k, v) for k, v in correlations.items() if v < -0.2 and k.split("-")[0] != k.split("-")[1]]
    
    if strong_positive:
        print("\nPositive correlations (values that tend to co-occur):")
        for pair, corr in sorted(strong_positive, key=lambda x: -x[1])[:3]:
            print(f"  - {pair}: r = {corr:.2f}")
    
    if negative:
        print("\nNegative correlations (values that are mutually exclusive):")
        for pair, corr in sorted(negative, key=lambda x: x[1])[:3]:
            print(f"  - {pair}: r = {corr:.2f}")
    
    # Extreme articles analysis
    print("\n" + "=" * 80)
    print("PART 2: EXTREME ARTICLES BY VALUE")
    print("=" * 80)
    
    extremes = analyze_extremes(scored_articles, value_labels)
    
    for label in value_labels:
        print(f"\n[{label.upper()}]")
        print("  Highest scoring:")
        for score, title in extremes[label]['highest']:
            print(f"    [{score:.0%}] {title}")
        print("  Lowest scoring:")
        for score, title in extremes[label]['lowest']:
            print(f"    [{score:.0%}] {title}")
    
    # Value distribution analysis
    print("\n" + "=" * 80)
    print("PART 3: ARTICLE DISTRIBUTION BY DOMINANT VALUE")
    print("=" * 80)
    
    distribution = analyze_value_distribution(scored_articles, value_labels)
    
    print("\nHow many articles have each value as dominant:")
    for label, count in distribution['dominant_value_distribution'].items():
        pct = count / distribution['total_articles'] * 100
        bar = "#" * int(pct / 5)
        print(f"  {label:<15} {count:>3} articles ({pct:>5.1f}%) {bar}")
    
    print(f"  {'Balanced':<15} {distribution['balanced_articles']:>3} articles")
    
    # Insights for report
    print("\n" + "=" * 80)
    print("PART 4: KEY INSIGHTS FOR REPORT")
    print("=" * 80)
    
    # Find strongest correlations
    all_pairs = [(k, v) for k, v in correlations.items() if k.split("-")[0] != k.split("-")[1]]
    strongest = max(all_pairs, key=lambda x: abs(x[1]))
    
    insights = []
    
    # Insight 1: Correlation patterns
    urg_opt_corr = correlations.get("Urgent-Optimistic", 0)
    if urg_opt_corr < 0:
        insights.append(f"Urgent and Optimistic are NEGATIVELY correlated (r={urg_opt_corr:.2f}), meaning crisis news rarely feels hopeful - this reflects journalistic framing where problems are emphasized.")
    
    edu_con_corr = correlations.get("Educational-Controversial", 0)
    insights.append(f"Educational and Controversial have correlation r={edu_con_corr:.2f}, suggesting {'explainers often tackle divisive topics' if edu_con_corr > 0.2 else 'educational content tends to avoid controversy'}.")
    
    # Insight 2: Distribution imbalance
    dominant = distribution['dominant_value_distribution']
    most_common = max(dominant, key=dominant.get)
    least_common = min(dominant, key=dominant.get)
    insights.append(f"Most articles are dominated by '{most_common}' ({dominant[most_common]} articles), while '{least_common}' dominates only {dominant[least_common]} articles - showing news content imbalance.")
    
    print("\nQuotable insights for your report:")
    for i, insight in enumerate(insights, 1):
        print(f"\n{i}. {insight}")
    
    # Save results
    results = {
        'correlations': correlations,
        'extremes': {k: {'highest': [(s, t) for s, t in v['highest']], 
                        'lowest': [(s, t) for s, t in v['lowest']]} 
                    for k, v in extremes.items()},
        'distribution': distribution,
        'insights': insights
    }
    
    output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'analysis', 'correlation_analysis.json')
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n[SAVED] Results saved to: analysis/correlation_analysis.json")
    print("\n[COMPLETE] Correlation analysis finished!")


if __name__ == "__main__":
    main()

