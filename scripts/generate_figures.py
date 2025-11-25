"""
Generate Publication-Quality Figures for CMPT419 Report

This script creates visualizations from the analysis JSON files in the analysis/ folder.
All figures are designed to be included directly in an academic report.

INSIGHTS VISUALIZED:
1. BART Model Bias - Shows how model scores different value dimensions (Fig 1)
2. Value Correlation Heatmap - Shows relationships between dimensions (Fig 2)
3. Article Persona Distribution - Shows content imbalance (Fig 3)
4. Ranking Volatility - Shows how rankings change with preferences (Fig 4)
5. Engagement vs Values Comparison - Shows buried/surfaced articles (Fig 5)
6. Diversity Analysis - Shows filter bubble effects (Fig 6)
7. Configuration Performance Comparison - Shows avg scores (Fig 7)

DATA SOURCES:
- analysis/scoring_analysis_results.json
- analysis/correlation_analysis.json
- analysis/clustering_analysis.json
- analysis/sensitivity_analysis.json
- analysis/engagement_vs_values.json
- analysis/diversity_analysis.json

OUTPUT:
- reports/figures/*.png (publication-quality figures)

USAGE:
    cd value-news-feed
    python scripts/generate_figures.py

Author: CMPT419 Project
Date: November 2024
"""

import json
import os
import sys

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Set publication-quality defaults
plt.rcParams.update({
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.labelsize': 12,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 16,
    'figure.dpi': 150,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# Define consistent colors for value dimensions
VALUE_COLORS = {
    'Optimistic': '#4CAF50',      # Green
    'Educational': '#2196F3',      # Blue
    'Urgent': '#F44336',           # Red
    'Controversial': '#FF9800',    # Orange
}

# Output directory
FIGURES_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'reports', 'figures')
ANALYSIS_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'analysis')


def load_json(filename):
    """Load a JSON file from the analysis directory."""
    filepath = os.path.join(ANALYSIS_DIR, filename)
    with open(filepath, 'r') as f:
        return json.load(f)


def fig1_bart_bias():
    """
    Figure 1: BART Model Scoring Bias
    
    Shows the average scores for each value dimension, revealing
    the model's inherent bias toward Urgent/Controversial content.
    
    Key insight: Optimistic averages 14% while Urgent averages 81%.
    """
    print("[1/7] Generating BART Bias figure...")
    
    data = load_json('scoring_analysis_results.json')
    stats = data['raw_score_stats']
    
    values = list(stats.keys())
    avgs = [stats[v]['avg'] * 100 for v in values]
    mins = [stats[v]['min'] * 100 for v in values]
    maxs = [stats[v]['max'] * 100 for v in values]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(values))
    width = 0.6
    
    # Create bars with colors
    colors = [VALUE_COLORS[v] for v in values]
    bars = ax.bar(x, avgs, width, color=colors, edgecolor='black', linewidth=1.2)
    
    # Add error bars for min/max range
    for i, (avg, mn, mx) in enumerate(zip(avgs, mins, maxs)):
        ax.plot([i, i], [mn, mx], 'k-', linewidth=2, alpha=0.5)
        ax.plot([i-0.1, i+0.1], [mn, mn], 'k-', linewidth=2, alpha=0.5)
        ax.plot([i-0.1, i+0.1], [mx, mx], 'k-', linewidth=2, alpha=0.5)
    
    # Add value labels on bars
    for bar, avg in zip(bars, avgs):
        height = bar.get_height()
        ax.annotate(f'{avg:.1f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 5),
                    textcoords="offset points",
                    ha='center', va='bottom',
                    fontsize=14, fontweight='bold')
    
    ax.set_xlabel('Value Dimension')
    ax.set_ylabel('Average Score (%)')
    ax.set_title('BART Model Scoring Bias Across Value Dimensions\n(Error bars show min-max range)', 
                 fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(values)
    ax.set_ylim(0, 110)
    
    # Add annotation
    ax.annotate('81% avg\n(Crisis-focused)', xy=(2, 81), xytext=(2.5, 95),
                arrowprops=dict(arrowstyle='->', color='gray'),
                fontsize=9, color='gray')
    ax.annotate('14% avg\n(Hope is rare)', xy=(0, 14), xytext=(-0.3, 35),
                arrowprops=dict(arrowstyle='->', color='gray'),
                fontsize=9, color='gray')
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig1_bart_bias.png'))
    plt.close()
    print("    Saved: fig1_bart_bias.png")


def fig2_correlation_heatmap():
    """
    Figure 2: Value Dimension Correlation Matrix
    
    Shows how value dimensions correlate with each other.
    
    Key insight: Urgent+Controversial = +0.68, Educational+Urgent = -0.58
    """
    print("[2/7] Generating Correlation Heatmap...")
    
    data = load_json('correlation_analysis.json')
    corr = data['correlations']
    
    values = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    n = len(values)
    
    # Build correlation matrix
    matrix = np.zeros((n, n))
    for i, v1 in enumerate(values):
        for j, v2 in enumerate(values):
            key = f"{v1}-{v2}"
            matrix[i, j] = corr.get(key, 0)
    
    fig, ax = plt.subplots(figsize=(8, 7))
    
    # Create heatmap
    im = ax.imshow(matrix, cmap='RdBu_r', vmin=-1, vmax=1, aspect='auto')
    
    # Add colorbar
    cbar = ax.figure.colorbar(im, ax=ax, fraction=0.046, pad=0.04)
    cbar.ax.set_ylabel('Correlation Coefficient', rotation=-90, va="bottom")
    
    # Add labels
    ax.set_xticks(np.arange(n))
    ax.set_yticks(np.arange(n))
    ax.set_xticklabels(values)
    ax.set_yticklabels(values)
    
    # Rotate x labels
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    
    # Add correlation values
    for i in range(n):
        for j in range(n):
            val = matrix[i, j]
            color = 'white' if abs(val) > 0.5 else 'black'
            text = ax.text(j, i, f'{val:.2f}',
                          ha="center", va="center", color=color, fontsize=11)
    
    ax.set_title('Value Dimension Correlation Matrix\n(Pearson correlation coefficients)', 
                 fontweight='bold')
    
    # Add annotation for key correlations
    fig.text(0.5, -0.02, 
             'Key: Urgent+Controversial=+0.68 (co-occur), Educational+Urgent=-0.58 (mutually exclusive)',
             ha='center', fontsize=9, style='italic')
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig2_correlation_heatmap.png'))
    plt.close()
    print("    Saved: fig2_correlation_heatmap.png")


def fig3_persona_distribution():
    """
    Figure 3: Article Persona Distribution
    
    Shows how articles cluster into different "personas" based on value profiles.
    
    Key insight: 61% Crisis Reporter, only 3% Solutions Journalist
    """
    print("[3/7] Generating Persona Distribution...")
    
    data = load_json('clustering_analysis.json')
    personas = data['persona_distribution']
    
    # Sort by count
    sorted_personas = sorted(personas.items(), key=lambda x: x[1], reverse=True)
    labels = [p[0] for p in sorted_personas]
    sizes = [p[1] for p in sorted_personas]
    total = sum(sizes)
    
    # Colors - emphasize Crisis Reporter and Solutions Journalist
    colors = ['#F44336', '#4CAF50', '#2196F3', '#FF9800', '#9C27B0', '#00BCD4', '#795548', '#607D8B']
    
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Create horizontal bar chart
    y_pos = np.arange(len(labels))
    bars = ax.barh(y_pos, sizes, color=colors[:len(labels)], edgecolor='black')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels)
    ax.invert_yaxis()  # Largest at top
    ax.set_xlabel('Number of Articles')
    ax.set_title('Article Persona Distribution\n(How articles cluster by value profile)', 
                 fontweight='bold')
    
    # Add percentage labels
    for i, (bar, size) in enumerate(zip(bars, sizes)):
        pct = size / total * 100
        ax.annotate(f'{size} ({pct:.0f}%)',
                    xy=(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2),
                    va='center', fontsize=10)
    
    # Highlight key finding
    ax.annotate('Crisis journalism\ndominates (61%)',
                xy=(20, 0), xytext=(25, 1.5),
                arrowprops=dict(arrowstyle='->', color='red'),
                fontsize=9, color='red')
    
    ax.annotate('Solutions journalism\nis rare (3%)',
                xy=(1, 1), xytext=(10, 2.5),
                arrowprops=dict(arrowstyle='->', color='green'),
                fontsize=9, color='green')
    
    ax.set_xlim(0, max(sizes) + 10)
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig3_persona_distribution.png'))
    plt.close()
    print("    Saved: fig3_persona_distribution.png")


def fig4_ranking_volatility():
    """
    Figure 4: Article Ranking Volatility
    
    Shows how much articles move in rankings depending on user preferences.
    
    Key insight: Some articles swing 28 positions based on value weights.
    """
    print("[4/7] Generating Ranking Volatility figure...")
    
    data = load_json('sensitivity_analysis.json')
    volatile = data['volatility_analysis'][:8]
    stable = data['stable_articles'][:5]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Left: Most Volatile
    titles = [a['title'][:30] + '...' for a in volatile]
    spreads = [a['rank_spread'] for a in volatile]
    min_ranks = [a['min_rank'] for a in volatile]
    max_ranks = [a['max_rank'] for a in volatile]
    
    y_pos = np.arange(len(titles))
    
    # Plot range bars
    for i, (mn, mx) in enumerate(zip(min_ranks, max_ranks)):
        ax1.plot([mn, mx], [i, i], 'o-', color='#F44336', linewidth=3, markersize=8)
    
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(titles, fontsize=9)
    ax1.set_xlabel('Rank Position')
    ax1.set_title('Most VOLATILE Articles\n(High sensitivity to user preferences)', fontweight='bold')
    ax1.set_xlim(0, 35)
    ax1.invert_yaxis()
    
    # Add spread labels
    for i, spread in enumerate(spreads):
        ax1.annotate(f'{spread}-pos swing', xy=(max_ranks[i]+1, i), va='center', fontsize=9, color='red')
    
    # Right: Most Stable
    titles = [a['title'][:30] + '...' for a in stable]
    spreads = [a['rank_spread'] for a in stable]
    min_ranks = [a['min_rank'] for a in stable]
    max_ranks = [a['max_rank'] for a in stable]
    
    y_pos = np.arange(len(titles))
    
    for i, (mn, mx) in enumerate(zip(min_ranks, max_ranks)):
        ax2.plot([mn, mx], [i, i], 'o-', color='#4CAF50', linewidth=3, markersize=8)
    
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(titles, fontsize=9)
    ax2.set_xlabel('Rank Position')
    ax2.set_title('Most STABLE Articles\n(Rank regardless of preferences)', fontweight='bold')
    ax2.set_xlim(0, 35)
    ax2.invert_yaxis()
    
    for i, spread in enumerate(spreads):
        ax2.annotate(f'{spread}-pos swing', xy=(max_ranks[i]+1, i), va='center', fontsize=9, color='green')
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig4_ranking_volatility.png'))
    plt.close()
    print("    Saved: fig4_ranking_volatility.png")


def fig5_engagement_vs_values():
    """
    Figure 5: Engagement Algorithm vs Value-Sensitive Ranking
    
    Shows how articles that rank high in engagement would be buried
    by value-sensitive ranking (and vice versa).
    
    Key insight: 80% different content between engagement and values.
    """
    print("[5/7] Generating Engagement vs Values figure...")
    
    data = load_json('engagement_vs_values.json')
    
    # Get articles surfaced by values but buried by engagement
    surfaced = data['surfaced_by_values'][:6]
    buried = data['buried_by_engagement'][:6]
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 7))
    
    # Left: Surfaced by Values (buried by engagement)
    titles = [a['title'][:35] + '...' for a in surfaced]
    value_ranks = [a['value_rank'] for a in surfaced]
    eng_ranks = [a['engagement_rank'] for a in surfaced]
    
    y_pos = np.arange(len(titles))
    width = 0.35
    
    bars1 = ax1.barh(y_pos - width/2, value_ranks, width, label='Value-Sensitive Rank', 
                     color='#4CAF50', edgecolor='black')
    bars2 = ax1.barh(y_pos + width/2, eng_ranks, width, label='Engagement Rank', 
                     color='#F44336', edgecolor='black')
    
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(titles, fontsize=9)
    ax1.set_xlabel('Rank Position (lower is better)')
    ax1.set_title('Educational Content SURFACED by Values\n(Would be buried by engagement)', 
                  fontweight='bold')
    ax1.legend(loc='lower right')
    ax1.invert_yaxis()
    
    # Add difference annotations
    for i, (v, e) in enumerate(zip(value_ranks, eng_ranks)):
        diff = e - v
        ax1.annotate(f'+{diff} pos', xy=(max(v, e) + 1, i), va='center', fontsize=9, color='green')
    
    # Right: Buried by Values (surfaced by engagement)
    titles = [a['title'][:35] + '...' for a in buried]
    value_ranks = [a['value_rank'] for a in buried]
    eng_ranks = [a['engagement_rank'] for a in buried]
    
    y_pos = np.arange(len(titles))
    
    bars1 = ax2.barh(y_pos - width/2, eng_ranks, width, label='Engagement Rank', 
                     color='#F44336', edgecolor='black')
    bars2 = ax2.barh(y_pos + width/2, value_ranks, width, label='Value-Sensitive Rank', 
                     color='#4CAF50', edgecolor='black')
    
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(titles, fontsize=9)
    ax2.set_xlabel('Rank Position (lower is better)')
    ax2.set_title('Clickbait/Controversy DEMOTED by Values\n(Would dominate engagement feeds)', 
                  fontweight='bold')
    ax2.legend(loc='lower right')
    ax2.invert_yaxis()
    
    for i, (v, e) in enumerate(zip(value_ranks, eng_ranks)):
        diff = v - e
        ax2.annotate(f'-{diff} pos', xy=(max(v, e) + 1, i), va='center', fontsize=9, color='red')
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig5_engagement_vs_values.png'))
    plt.close()
    print("    Saved: fig5_engagement_vs_values.png")


def fig6_diversity_analysis():
    """
    Figure 6: Filter Bubble Analysis
    
    Shows how different configurations create different levels of content diversity.
    
    Key insight: Engagement creates 70% concentration; balanced improves diversity 60%.
    """
    print("[6/7] Generating Diversity Analysis figure...")
    
    data = load_json('diversity_analysis.json')
    configs = data['config_diversity']
    bubbles = data['filter_bubble_analysis']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Left: Entropy comparison
    config_names = list(configs.keys())
    entropies = [configs[c]['entropy'] for c in config_names]
    
    colors = ['#F44336' if 'Engagement' in c else '#4CAF50' if 'Balanced' in c else '#2196F3' 
              for c in config_names]
    
    y_pos = np.arange(len(config_names))
    bars = ax1.barh(y_pos, entropies, color=colors, edgecolor='black')
    
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(config_names, fontsize=10)
    ax1.set_xlabel('Entropy (higher = more diverse)')
    ax1.set_title('Content Diversity by Configuration\n(Shannon entropy of value distribution)', 
                  fontweight='bold')
    ax1.set_xlim(0, 1.1)
    ax1.axvline(x=0.5, color='gray', linestyle='--', alpha=0.5, label='Midpoint')
    ax1.invert_yaxis()
    
    for bar, ent in zip(bars, entropies):
        ax1.annotate(f'{ent:.2f}', xy=(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2),
                     va='center', fontsize=10)
    
    # Right: Filter bubble visualization (stacked bar)
    config_names = ['Engagement-Optimized', 'News Junkie', 'Lifelong Learner', 'Morning Motivation', 'Balanced']
    
    values = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    
    # Get distributions
    dist_data = {c: bubbles[c]['distribution'] for c in config_names}
    
    bottom = np.zeros(len(config_names))
    
    for value in values:
        counts = [dist_data[c].get(value, 0) for c in config_names]
        ax2.barh(config_names, counts, left=bottom, label=value, 
                color=VALUE_COLORS[value], edgecolor='black', linewidth=0.5)
        bottom += counts
    
    ax2.set_xlabel('Number of Articles in Top 10')
    ax2.set_title('Value Distribution in Top 10 Results\n(Filter bubble visualization)', 
                  fontweight='bold')
    ax2.legend(loc='lower right', title='Value')
    ax2.invert_yaxis()
    
    # Add bubble score annotation
    for i, c in enumerate(config_names):
        score = bubbles[c]['bubble_score']
        dominant = bubbles[c]['dominant_value']
        ax2.annotate(f'{score*100:.0f}% in {dominant[:3]}', xy=(10.5, i), 
                     va='center', fontsize=9, color='gray')
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig6_diversity_analysis.png'))
    plt.close()
    print("    Saved: fig6_diversity_analysis.png")


def fig7_config_performance():
    """
    Figure 7: Configuration Performance Comparison
    
    Shows average match scores and spread for different user configurations.
    
    Key insight: Different configs produce very different average scores.
    """
    print("[7/7] Generating Configuration Performance figure...")
    
    data = load_json('scoring_analysis_results.json')
    configs = data['config_results']
    
    # Filter to interesting configs
    config_names = [c['config'] for c in configs]
    avgs = [c['avg'] for c in configs]
    mins = [c['min'] for c in configs]
    maxs = [c['max'] for c in configs]
    spreads = [c['spread'] for c in configs]
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    x = np.arange(len(config_names))
    width = 0.5
    
    # Color based on avg score
    colors = plt.cm.RdYlGn([a/100 for a in avgs])
    
    bars = ax.bar(x, avgs, width, color=colors, edgecolor='black', linewidth=1.2)
    
    # Error bars for min/max
    for i, (avg, mn, mx) in enumerate(zip(avgs, mins, maxs)):
        ax.plot([i, i], [mn, mx], 'k-', linewidth=2, alpha=0.5)
        ax.plot([i-0.1, i+0.1], [mn, mn], 'k-', linewidth=2, alpha=0.5)
        ax.plot([i-0.1, i+0.1], [mx, mx], 'k-', linewidth=2, alpha=0.5)
    
    # Add value labels
    for bar, avg, spread in zip(bars, avgs, spreads):
        height = bar.get_height()
        ax.annotate(f'{avg:.0f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 5),
                    textcoords="offset points",
                    ha='center', va='bottom', fontsize=11, fontweight='bold')
        ax.annotate(f'({spread:.0f} spread)',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, -15),
                    textcoords="offset points",
                    ha='center', va='top', fontsize=8, color='gray')
    
    ax.set_xlabel('User Configuration')
    ax.set_ylabel('Average Match Score (%)')
    ax.set_title('Match Score Performance by Configuration\n(Error bars show min-max range)', 
                 fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([c.replace(' ', '\n') for c in config_names], fontsize=9)
    ax.set_ylim(0, 110)
    
    plt.tight_layout()
    plt.savefig(os.path.join(FIGURES_DIR, 'fig7_config_performance.png'))
    plt.close()
    print("    Saved: fig7_config_performance.png")


def main():
    """Generate all figures for the report."""
    print("=" * 60)
    print("GENERATING PUBLICATION-QUALITY FIGURES")
    print("=" * 60)
    print(f"\nOutput directory: {FIGURES_DIR}\n")
    
    # Ensure output directory exists
    os.makedirs(FIGURES_DIR, exist_ok=True)
    
    # Generate all figures
    fig1_bart_bias()
    fig2_correlation_heatmap()
    fig3_persona_distribution()
    fig4_ranking_volatility()
    fig5_engagement_vs_values()
    fig6_diversity_analysis()
    fig7_config_performance()
    
    print("\n" + "=" * 60)
    print("ALL FIGURES GENERATED SUCCESSFULLY!")
    print("=" * 60)
    print(f"\nFind your figures in: {FIGURES_DIR}")
    print("\nFigures created:")
    print("  1. fig1_bart_bias.png         - BART model scoring bias")
    print("  2. fig2_correlation_heatmap.png - Value dimension correlations")
    print("  3. fig3_persona_distribution.png - Article persona breakdown")
    print("  4. fig4_ranking_volatility.png  - Ranking sensitivity")
    print("  5. fig5_engagement_vs_values.png - Engagement comparison")
    print("  6. fig6_diversity_analysis.png  - Filter bubble analysis")
    print("  7. fig7_config_performance.png  - Configuration comparison")
    print("\nAll figures are 300 DPI PNG, ready for report inclusion.")


if __name__ == "__main__":
    main()

