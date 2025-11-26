"""
Generate Publication-Quality Figures for CMPT419 Report
========================================================
Creates visualizations from analysis data for the academic report.

DATA SOURCES:
- analysis/scored_articles_dataset.json (250 real articles with scores)
- analysis/scoring_analysis_results.json
- analysis/engagement_vs_values.json
- analysis/diversity_analysis.json
- analysis/headline_vs_fulltext.json

OUTPUT:
- reports/figures/*.png (publication-quality figures at 300 DPI)

USAGE:
    cd value-news-feed
    python scripts/generate_figures.py
"""

import json
import os
import sys
import math
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Set publication-quality defaults
plt.rcParams.update({
    'font.size': 11,
    'font.family': 'sans-serif',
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

# Paths
FIGURES_DIR = Path(__file__).parent.parent / 'reports' / 'figures'
ANALYSIS_DIR = Path(__file__).parent.parent / 'analysis'


def load_json(filename):
    """Load a JSON file from the analysis directory."""
    filepath = ANALYSIS_DIR / filename
    if not filepath.exists():
        print(f"  WARNING: {filename} not found, skipping dependent figures")
        return None
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def fig1_bart_bias():
    """
    Figure 1: BART Model Scoring Bias
    Shows inherent bias toward Urgent/Controversial content.
    """
    print("[1/7] Generating BART Bias figure...")
    
    data = load_json('scored_articles_dataset.json')
    if not data:
        return
    
    articles = data['articles']
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    # Calculate statistics from raw scores
    stats = {v: [] for v in value_labels}
    for article in articles:
        for v in value_labels:
            score = article.get('raw_scores', {}).get(v, 0)
            stats[v].append(score)
    
    avgs = [np.mean(stats[v]) for v in value_labels]
    mins = [np.min(stats[v]) for v in value_labels]
    maxs = [np.max(stats[v]) for v in value_labels]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(value_labels))
    width = 0.6
    
    colors = [VALUE_COLORS[v] for v in value_labels]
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
                    xytext=(0, 5), textcoords="offset points",
                    ha='center', va='bottom', fontsize=14, fontweight='bold')
    
    ax.set_xlabel('Value Dimension')
    ax.set_ylabel('Average Score (%)')
    ax.set_title(f'BART Model Scoring Bias (n={len(articles)} articles)\nError bars show min-max range', 
                 fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(value_labels)
    ax.set_ylim(0, 110)
    
    # Add annotations
    urgent_idx = value_labels.index('Urgent')
    opt_idx = value_labels.index('Optimistic')
    ax.annotate(f'{avgs[urgent_idx]:.0f}% avg\n(Crisis-focused)', 
                xy=(urgent_idx, avgs[urgent_idx]), xytext=(urgent_idx+0.5, 95),
                arrowprops=dict(arrowstyle='->', color='gray'),
                fontsize=9, color='gray')
    ax.annotate(f'{avgs[opt_idx]:.0f}% avg\n(Hope is rare)', 
                xy=(opt_idx, avgs[opt_idx]), xytext=(opt_idx-0.3, 35),
                arrowprops=dict(arrowstyle='->', color='gray'),
                fontsize=9, color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig1_bart_bias.png')
    plt.close()
    print("    Saved: fig1_bart_bias.png")


def fig2_score_by_topic():
    """
    Figure 2: Score Distribution by News Topic
    Shows how different topics score on each value dimension.
    """
    print("[2/7] Generating Score by Topic figure...")
    
    data = load_json('scored_articles_dataset.json')
    if not data:
        return
    
    articles = data['articles']
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    # Group by topic
    topics = {}
    for article in articles:
        topic = article.get('topic_query', 'Unknown')
        if topic not in topics:
            topics[topic] = {v: [] for v in value_labels}
        for v in value_labels:
            score = article.get('normalized_scores', {}).get(v, 0)
            topics[topic][v].append(score)
    
    # Calculate means
    topic_names = sorted(topics.keys())
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    x = np.arange(len(topic_names))
    width = 0.2
    
    for i, value in enumerate(value_labels):
        means = [np.mean(topics[t][value]) for t in topic_names]
        offset = (i - 1.5) * width
        bars = ax.bar(x + offset, means, width, label=value, color=VALUE_COLORS[value], edgecolor='black')
    
    ax.set_xlabel('News Topic')
    ax.set_ylabel('Average Normalized Score (%)')
    ax.set_title(f'Value Scores by News Topic (n={len(articles)} articles)', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([t.replace(' ', '\n') for t in topic_names], fontsize=9)
    ax.legend(title='Value')
    ax.set_ylim(0, 100)
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig2_score_by_topic.png')
    plt.close()
    print("    Saved: fig2_score_by_topic.png")


def fig3_config_comparison():
    """
    Figure 3: Configuration Performance Comparison
    Shows how different user personas get different average scores.
    """
    print("[3/7] Generating Configuration Comparison figure...")
    
    data = load_json('scoring_analysis_results.json')
    if not data:
        return
    
    configs = data['config_results']
    
    config_names = [c['config'] for c in configs]
    avgs = [c['avg'] for c in configs]
    spreads = [c['spread'] for c in configs]
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    x = np.arange(len(config_names))
    colors = plt.cm.RdYlGn([a/100 for a in avgs])
    
    bars = ax.bar(x, avgs, 0.6, color=colors, edgecolor='black', linewidth=1.2)
    
    # Add value labels
    for bar, avg, spread in zip(bars, avgs, spreads):
        height = bar.get_height()
        ax.annotate(f'{avg:.0f}%',
                    xy=(bar.get_x() + bar.get_width() / 2, height),
                    xytext=(0, 5), textcoords="offset points",
                    ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_xlabel('User Configuration')
    ax.set_ylabel('Average Match Score (%)')
    ax.set_title('Average Match Score by User Configuration', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([c.replace(' ', '\n').replace(':', '\n') for c in config_names], fontsize=8)
    ax.set_ylim(0, 100)
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig3_config_comparison.png')
    plt.close()
    print("    Saved: fig3_config_comparison.png")


def fig4_engagement_vs_values():
    """
    Figure 4: Engagement vs Value-Sensitive Ranking
    Shows overlap statistics between engagement and value-based rankings.
    """
    print("[4/7] Generating Engagement vs Values figure...")
    
    data = load_json('engagement_vs_values.json')
    if not data:
        return
    
    overlap_stats = data['overlap_stats']
    
    configs = list(overlap_stats.keys())
    overlaps = [overlap_stats[c]['overlap'] for c in configs]
    unique_surfaced = [overlap_stats[c]['unique_surfaced'] for c in configs]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(configs))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, overlaps, width, label='Overlap with Engagement', 
                   color='#F44336', edgecolor='black')
    bars2 = ax.bar(x + width/2, unique_surfaced, width, label='Unique to Values', 
                   color='#4CAF50', edgecolor='black')
    
    ax.set_xlabel('User Configuration')
    ax.set_ylabel('Number of Articles (out of 20)')
    ax.set_title('Engagement vs Value-Sensitive Ranking: Top 20 Comparison', fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels([c.replace(' ', '\n') for c in configs], fontsize=9)
    ax.legend()
    ax.set_ylim(0, 22)
    
    # Add value labels
    for bar in bars1:
        height = bar.get_height()
        ax.annotate(f'{int(height)}', xy=(bar.get_x() + bar.get_width()/2, height),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')
    for bar in bars2:
        height = bar.get_height()
        ax.annotate(f'{int(height)}', xy=(bar.get_x() + bar.get_width()/2, height),
                    xytext=(0, 3), textcoords="offset points", ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig4_engagement_vs_values.png')
    plt.close()
    print("    Saved: fig4_engagement_vs_values.png")


def fig5_diversity_entropy():
    """
    Figure 5: Content Diversity by Configuration
    Shows Shannon entropy measuring how diverse recommendations are.
    """
    print("[5/7] Generating Diversity Entropy figure...")
    
    data = load_json('diversity_analysis.json')
    if not data:
        return
    
    configs = data['config_diversity']
    
    config_names = list(configs.keys())
    entropies = [configs[c]['entropy'] for c in config_names]
    
    # Sort by entropy
    sorted_data = sorted(zip(config_names, entropies), key=lambda x: x[1], reverse=True)
    config_names = [x[0] for x in sorted_data]
    entropies = [x[1] for x in sorted_data]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['#F44336' if 'Engagement' in c else '#4CAF50' if ent > 0.7 else '#2196F3' 
              for c, ent in zip(config_names, entropies)]
    
    y_pos = np.arange(len(config_names))
    bars = ax.barh(y_pos, entropies, color=colors, edgecolor='black')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(config_names, fontsize=10)
    ax.set_xlabel('Shannon Entropy (higher = more diverse)')
    ax.set_title('Content Diversity by Configuration\n(Measures evenness of value distribution in Top 20)', 
                 fontweight='bold')
    ax.set_xlim(0, 1.1)
    ax.axvline(x=0.5, color='gray', linestyle='--', alpha=0.5)
    ax.invert_yaxis()
    
    for bar, ent in zip(bars, entropies):
        ax.annotate(f'{ent:.2f}', xy=(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2),
                    va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig5_diversity_entropy.png')
    plt.close()
    print("    Saved: fig5_diversity_entropy.png")


def fig6_filter_bubble():
    """
    Figure 6: Filter Bubble Visualization
    Shows how different configs concentrate on different values.
    """
    print("[6/7] Generating Filter Bubble figure...")
    
    data = load_json('diversity_analysis.json')
    if not data:
        return
    
    bubbles = data['filter_bubble_analysis']
    value_labels = ["Optimistic", "Urgent", "Educational", "Controversial"]
    
    config_names = ['Engagement-Optimized', 'News Junkie', 'Lifelong Learner', 'Morning Motivation', 'Balanced']
    config_names = [c for c in config_names if c in bubbles]
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    bottom = np.zeros(len(config_names))
    
    for value in value_labels:
        counts = [bubbles[c]['distribution'].get(value, 0) for c in config_names]
        ax.barh(config_names, counts, left=bottom, label=value, 
               color=VALUE_COLORS[value], edgecolor='black', linewidth=0.5)
        bottom += counts
    
    ax.set_xlabel('Number of Articles in Top 20')
    ax.set_title('Value Distribution in Top 20 Results (Filter Bubble Analysis)', fontweight='bold')
    # Move legend outside plot to avoid overlap
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.12), ncol=4, title='Value')
    ax.invert_yaxis()
    
    # Add concentration annotations
    for i, c in enumerate(config_names):
        score = bubbles[c]['bubble_score']
        dominant = bubbles[c]['dominant_value']
        ax.annotate(f'{score*100:.0f}% {dominant[:3]}', xy=(21, i), 
                    va='center', fontsize=9, color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig6_filter_bubble.png')
    plt.close()
    print("    Saved: fig6_filter_bubble.png")


def fig7_headline_distortion():
    """
    Figure 7: Headline vs Full-Text Score Distortion
    Shows how headlines misrepresent article content.
    """
    print("[7/7] Generating Headline Distortion figure...")
    
    data = load_json('headline_vs_fulltext.json')
    if not data:
        return
    
    stats = data['aggregate_stats']
    value_labels = list(stats.keys())
    
    headline_avgs = [stats[v]['headline_avg'] for v in value_labels]
    fulltext_avgs = [stats[v]['fulltext_avg'] for v in value_labels]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    x = np.arange(len(value_labels))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, headline_avgs, width, label='Headline Only', 
                   color='#FF9800', edgecolor='black')
    bars2 = ax.bar(x + width/2, fulltext_avgs, width, label='Full Text', 
                   color='#2196F3', edgecolor='black')
    
    ax.set_xlabel('Value Dimension')
    ax.set_ylabel('Average Score (%)')
    ax.set_title(f'Headline vs Full-Text Scoring (n={data["n_articles"]} articles)\nHeadlines often misrepresent content', 
                 fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(value_labels)
    ax.legend()
    ax.set_ylim(0, 100)
    
    # Add difference annotations
    for i, (h, f) in enumerate(zip(headline_avgs, fulltext_avgs)):
        diff = h - f
        direction = "+" if diff > 0 else ""
        ax.annotate(f'{direction}{diff:.1f}%', xy=(i, max(h, f) + 3),
                    ha='center', fontsize=9, color='red' if abs(diff) > 5 else 'gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'fig7_headline_distortion.png')
    plt.close()
    print("    Saved: fig7_headline_distortion.png")


def main():
    """Generate all figures for the report."""
    print("=" * 60)
    print("GENERATING PUBLICATION-QUALITY FIGURES")
    print("=" * 60)
    print(f"\nOutput directory: {FIGURES_DIR}\n")
    
    # Ensure output directory exists
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    
    # Generate all figures
    fig1_bart_bias()
    fig2_score_by_topic()
    fig3_config_comparison()
    fig4_engagement_vs_values()
    fig5_diversity_entropy()
    fig6_filter_bubble()
    fig7_headline_distortion()
    
    print("\n" + "=" * 60)
    print("ALL FIGURES GENERATED!")
    print("=" * 60)
    print(f"\nFigures saved to: {FIGURES_DIR}")
    print("\nFigure list:")
    print("  1. fig1_bart_bias.png          - BART model scoring bias")
    print("  2. fig2_score_by_topic.png     - Scores by news topic")
    print("  3. fig3_config_comparison.png  - Configuration performance")
    print("  4. fig4_engagement_vs_values.png - Ranking comparison")
    print("  5. fig5_diversity_entropy.png  - Content diversity")
    print("  6. fig6_filter_bubble.png      - Filter bubble analysis")
    print("  7. fig7_headline_distortion.png - Headline vs full-text")
    print("\nAll figures are 300 DPI PNG, ready for report.")


if __name__ == "__main__":
    main()
