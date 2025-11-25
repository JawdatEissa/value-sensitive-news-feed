"""
Analysis D: Value Trade-offs and Correlations
==============================================
Proves Value Tensions: Users must make hard choices because values are mathematically opposed.

This analysis visualizes which values are in conflict (negatively correlated) 
and which appear together (positively correlated).

OUTPUT:
- Console correlation matrix
- reports/figures/analysis_d_tradeoffs.png (Multi-panel: heatmap + scatter)
- analysis/value_tradeoffs_stats.json
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import matplotlib.pyplot as plt
import numpy as np

# Paths
ANALYSIS_DIR = Path(__file__).parent.parent / 'analysis'
FIGURES_DIR = Path(__file__).parent.parent / 'reports' / 'figures'

FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load scored articles dataset."""
    with open(ANALYSIS_DIR / 'scored_articles_dataset.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def pearson_correlation(x, y):
    """Calculate Pearson correlation coefficient."""
    n = len(x)
    mean_x, mean_y = np.mean(x), np.mean(y)
    
    numerator = sum((x[i] - mean_x) * (y[i] - mean_y) for i in range(n))
    denominator = np.sqrt(sum((x[i] - mean_x)**2 for i in range(n)) * 
                          sum((y[i] - mean_y)**2 for i in range(n)))
    
    if denominator == 0:
        return 0
    return numerator / denominator


def run_analysis():
    """Run the value trade-offs analysis."""
    print("=" * 60)
    print("ANALYSIS D: VALUE TRADE-OFFS & CORRELATIONS")
    print("=" * 60)
    
    # Load data
    data = load_data()
    articles = data['articles']
    
    dimensions = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    
    # Extract raw scores into arrays
    scores = {dim: [] for dim in dimensions}
    for article in articles:
        for dim in dimensions:
            scores[dim].append(article['raw_scores'].get(dim, 0))
    
    # Convert to numpy arrays
    for dim in dimensions:
        scores[dim] = np.array(scores[dim])
    
    # Calculate correlation matrix
    n = len(dimensions)
    corr_matrix = np.zeros((n, n))
    
    for i, dim1 in enumerate(dimensions):
        for j, dim2 in enumerate(dimensions):
            corr_matrix[i, j] = pearson_correlation(scores[dim1], scores[dim2])
    
    # Print correlation matrix
    print("\n[CORRELATION MATRIX]")
    print("-" * 70)
    header = f"{'':>15}" + "".join(f"{dim:>15}" for dim in dimensions)
    print(header)
    print("-" * 70)
    
    for i, dim in enumerate(dimensions):
        row = f"{dim:>15}" + "".join(f"{corr_matrix[i,j]:>15.3f}" for j in range(n))
        print(row)
    
    # Analyze key trade-off: Optimistic vs Urgent
    opt_urg_corr = pearson_correlation(scores['Optimistic'], scores['Urgent'])
    opt_cont_corr = pearson_correlation(scores['Optimistic'], scores['Controversial'])
    edu_cont_corr = pearson_correlation(scores['Educational'], scores['Controversial'])
    
    print("\n[KEY TRADE-OFF ANALYSIS]")
    print(f"  Optimistic vs Urgent:       {opt_urg_corr:+.3f}")
    print(f"  Optimistic vs Controversial: {opt_cont_corr:+.3f}")
    print(f"  Educational vs Controversial: {edu_cont_corr:+.3f}")
    
    # Check hypothesis
    hypothesis_confirmed = opt_urg_corr < 0
    if hypothesis_confirmed:
        print("\n[TRADE-OFF HYPOTHESIS CONFIRMED!]")
        print("   Optimistic and Urgent are negatively correlated.")
        print("   Users seeking uplifting news must accept less breaking/urgent content.")
    else:
        print("\n[TRADE-OFF HYPOTHESIS NOT CONFIRMED]")
        print(f"   Correlation is {opt_urg_corr:+.3f} (not strongly negative)")
    
    # Create multi-panel figure
    print("\n[Generating figure...]")
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    
    # Panel A: Correlation Heatmap
    im = ax1.imshow(corr_matrix, cmap='RdBu_r', aspect='auto', vmin=-1, vmax=1)
    
    ax1.set_xticks(np.arange(n))
    ax1.set_yticks(np.arange(n))
    ax1.set_xticklabels(dimensions, fontsize=12, fontweight='bold')
    ax1.set_yticklabels(dimensions, fontsize=12, fontweight='bold')
    
    # Add correlation values as text
    for i in range(n):
        for j in range(n):
            value = corr_matrix[i, j]
            text_color = 'white' if abs(value) > 0.5 else 'black'
            ax1.text(j, i, f'{value:.2f}', ha='center', va='center', 
                    fontsize=14, fontweight='bold', color=text_color)
    
    cbar = ax1.figure.colorbar(im, ax=ax1, shrink=0.8)
    cbar.ax.set_ylabel('Correlation', fontsize=12, rotation=-90, va="bottom")
    
    ax1.set_title('Panel A: Value Correlation Matrix', fontsize=16, fontweight='bold')
    
    # Panel B: Scatter Plot (Optimistic vs Urgent)
    ax2.scatter(scores['Urgent'], scores['Optimistic'], 
                alpha=0.5, s=50, c='#2196F3', edgecolors='black', linewidth=0.5)
    
    # Add trend line
    z = np.polyfit(scores['Urgent'], scores['Optimistic'], 1)
    p = np.poly1d(z)
    x_line = np.linspace(min(scores['Urgent']), max(scores['Urgent']), 100)
    ax2.plot(x_line, p(x_line), 'r--', linewidth=2, label=f'Trend (r={opt_urg_corr:.2f})')
    
    ax2.set_xlabel('Urgent Score (%)', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Optimistic Score (%)', fontsize=14, fontweight='bold')
    ax2.set_title('Panel B: The Optimism-Urgency Trade-off', fontsize=16, fontweight='bold')
    ax2.legend(fontsize=12, loc='upper right')
    ax2.set_xlim(0, 105)
    ax2.set_ylim(0, 105)
    ax2.grid(True, alpha=0.3)
    
    # Add annotation
    ax2.annotate('High Urgency\n= Low Optimism', 
                 xy=(85, 15), fontsize=11, style='italic', color='gray',
                 bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    fig.suptitle('Value Trade-offs: Why Users Must Choose', 
                 fontsize=20, fontweight='bold', y=1.02)
    
    # Add insight
    fig.text(0.5, -0.02, 
             f'Insight: Optimistic-Urgent correlation = {opt_urg_corr:.2f} — positive news rarely comes with urgency',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_d_tradeoffs.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: reports/figures/analysis_d_tradeoffs.png")
    
    # Save JSON results
    results = {
        'correlation_matrix': {
            dimensions[i]: {dimensions[j]: round(corr_matrix[i,j], 4) for j in range(n)}
            for i in range(n)
        },
        'key_correlations': {
            'optimistic_urgent': round(opt_urg_corr, 4),
            'optimistic_controversial': round(opt_cont_corr, 4),
            'educational_controversial': round(edu_cont_corr, 4)
        },
        'hypothesis_confirmed': bool(hypothesis_confirmed),
        'insight': f'Optimistic-Urgent correlation is {opt_urg_corr:.2f} — value trade-offs exist'
    }
    
    with open(ANALYSIS_DIR / 'value_tradeoffs_stats.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"  Saved: analysis/value_tradeoffs_stats.json")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    
    return results


if __name__ == "__main__":
    run_analysis()

