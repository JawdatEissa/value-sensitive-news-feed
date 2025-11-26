"""
Generate Simple Insight Figures for Presentation
=================================================
Creates 5 clean, easy-to-understand visualizations for audience presentation.

Each figure conveys ONE clear message with minimal complexity.

OUTPUT: reports/figures/simple_insights/*.png
"""

import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

# Set clean, presentation-friendly defaults
plt.rcParams.update({
    'font.size': 14,
    'font.family': 'sans-serif',
    'axes.titlesize': 18,
    'axes.labelsize': 14,
    'xtick.labelsize': 12,
    'ytick.labelsize': 12,
    'legend.fontsize': 12,
    'figure.dpi': 150,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

# Colors
COLORS = {
    'optimistic': '#4CAF50',   # Green
    'educational': '#2196F3',   # Blue
    'urgent': '#F44336',        # Red
    'controversial': '#FF9800', # Orange
    'highlight': '#9C27B0',     # Purple
    'neutral': '#607D8B',       # Gray
}

# Paths
OUTPUT_DIR = Path(__file__).parent.parent / 'reports' / 'figures' / 'simple_insights'
ANALYSIS_DIR = Path(__file__).parent.parent / 'analysis'


def load_json(filename):
    """Load JSON from analysis folder."""
    with open(ANALYSIS_DIR / filename, 'r', encoding='utf-8') as f:
        return json.load(f)


def figure_a_ai_news_perception():
    """
    Figure A: What News Looks Like to AI
    Simple horizontal bar showing BART's average scores.
    """
    print("[A] Creating 'What News Looks Like to AI'...")
    
    data = load_json('scored_articles_dataset.json')
    articles = data['articles']
    
    # Calculate averages
    values = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    avgs = []
    for v in values:
        scores = [a['raw_scores'].get(v, 0) for a in articles]
        avgs.append(np.mean(scores))
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    colors = [COLORS['optimistic'], COLORS['educational'], COLORS['urgent'], COLORS['controversial']]
    y_pos = np.arange(len(values))
    
    bars = ax.barh(y_pos, avgs, color=colors, edgecolor='black', linewidth=1.5, height=0.6)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(values, fontsize=16, fontweight='bold')
    ax.set_xlabel('Average Score (%)', fontsize=14)
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    
    # Add value labels
    for bar, avg in zip(bars, avgs):
        ax.text(avg + 2, bar.get_y() + bar.get_height()/2, f'{avg:.0f}%',
                va='center', fontsize=16, fontweight='bold')
    
    # Title with insight
    ax.set_title('What AI Sees in 250 Real News Articles', fontsize=20, fontweight='bold', pad=20)
    
    # Add insight annotation
    fig.text(0.5, -0.08, 
             'Insight: AI finds 77% urgency but only 11% hope in news',
             ha='center', fontsize=14, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'fig_a_ai_news_perception.png', bbox_inches='tight')
    plt.close()
    print("    Saved: fig_a_ai_news_perception.png")


def figure_b_ranking_swings():
    """
    Figure B: Same Articles, Different Feed
    Shows dramatic ranking changes based on user values.
    """
    print("[B] Creating 'Same Articles, Different Feed'...")
    
    data = load_json('engagement_vs_values.json')
    surfaced = data['surfaced_by_values'][:5]  # Top 5 examples
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    articles = []
    eng_ranks = []
    val_ranks = []
    
    for item in surfaced:
        title = item['title'][:35] + '...' if len(item['title']) > 35 else item['title']
        articles.append(title)
        eng_ranks.append(item['engagement_rank'])
        val_ranks.append(item['value_rank'])
    
    y_pos = np.arange(len(articles))
    
    # Plot lines connecting engagement to value rank
    for i, (eng, val) in enumerate(zip(eng_ranks, val_ranks)):
        ax.plot([eng, val], [i, i], 'o-', color=COLORS['highlight'], 
                linewidth=3, markersize=12, alpha=0.8)
        # Add arrow
        ax.annotate('', xy=(val, i), xytext=(eng, i),
                    arrowprops=dict(arrowstyle='->', color=COLORS['optimistic'], lw=3))
    
    # Plot points
    ax.scatter(eng_ranks, y_pos, s=200, c=COLORS['urgent'], zorder=5, label='Engagement Rank', edgecolors='black')
    ax.scatter(val_ranks, y_pos, s=200, c=COLORS['optimistic'], zorder=5, label='Value Rank', edgecolors='black')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(articles, fontsize=11)
    ax.set_xlabel('Rank Position (lower = shown first)', fontsize=14)
    ax.set_xlim(0, 200)
    ax.invert_yaxis()
    # Move legend outside plot to avoid overlap
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, -0.15), ncol=2, fontsize=12)
    
    ax.set_title('Same Articles, Dramatically Different Rankings', fontsize=20, fontweight='bold', pad=20)
    
    # Add insight
    max_swing = max(e - v for e, v in zip(eng_ranks, val_ranks))
    fig.text(0.5, -0.08, 
             f'Insight: One article jumped {max_swing} positions when user values changed',
             ha='center', fontsize=14, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'fig_b_ranking_swings.png', bbox_inches='tight')
    plt.close()
    print("    Saved: fig_b_ranking_swings.png")


def figure_c_feed_difference():
    """
    Figure C: How Different Is Your Feed?
    Shows percentage of unique content vs engagement.
    """
    print("[C] Creating 'How Different Is Your Feed?'...")
    
    data = load_json('engagement_vs_values.json')
    overlap = data['overlap_stats']
    
    configs = ['Morning Motivation', 'Lifelong Learner', 'Balanced']
    differences = [overlap[c]['diversity_gain_pct'] for c in configs]
    
    fig, ax = plt.subplots(figsize=(10, 5))
    
    y_pos = np.arange(len(configs))
    colors = [COLORS['optimistic'], COLORS['educational'], COLORS['neutral']]
    
    bars = ax.barh(y_pos, differences, color=colors, edgecolor='black', linewidth=1.5, height=0.5)
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(configs, fontsize=16, fontweight='bold')
    ax.set_xlabel('Different Content vs Engagement Feed (%)', fontsize=14)
    ax.set_xlim(0, 100)
    ax.invert_yaxis()
    
    # Add percentage labels
    for bar, diff in zip(bars, differences):
        ax.text(diff + 2, bar.get_y() + bar.get_height()/2, f'{diff}%',
                va='center', fontsize=18, fontweight='bold')
    
    ax.set_title('How Different Could Your Feed Be?', fontsize=20, fontweight='bold', pad=20)
    
    fig.text(0.5, -0.08, 
             'Insight: Up to 95% of your feed could be content that engagement algorithms hide',
             ha='center', fontsize=14, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'fig_c_feed_difference.png', bbox_inches='tight')
    plt.close()
    print("    Saved: fig_c_feed_difference.png")


def figure_d_filter_bubble():
    """
    Figure D: The Filter Bubble Problem
    Side-by-side comparison of content concentration.
    """
    print("[D] Creating 'The Filter Bubble Problem'...")
    
    data = load_json('diversity_analysis.json')
    bubbles = data['filter_bubble_analysis']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    values = ['Optimistic', 'Urgent', 'Educational', 'Controversial']
    colors = [COLORS['optimistic'], COLORS['urgent'], COLORS['educational'], COLORS['controversial']]
    
    # Engagement-Optimized (left)
    eng_dist = bubbles['Engagement-Optimized']['distribution']
    eng_sizes = [eng_dist.get(v, 0) for v in values]
    
    wedges1, texts1, autotexts1 = ax1.pie(
        eng_sizes, labels=values, colors=colors, autopct='%1.0f%%',
        startangle=90, explode=[0.05]*4,
        textprops={'fontsize': 12, 'fontweight': 'bold'},
        wedgeprops={'edgecolor': 'black', 'linewidth': 2}
    )
    ax1.set_title('Engagement Feed\n(What algorithms show)', fontsize=16, fontweight='bold')
    
    # Balanced (right)
    bal_dist = bubbles['Balanced']['distribution']
    bal_sizes = [bal_dist.get(v, 0) for v in values]
    
    wedges2, texts2, autotexts2 = ax2.pie(
        bal_sizes, labels=values, colors=colors, autopct='%1.0f%%',
        startangle=90, explode=[0.05]*4,
        textprops={'fontsize': 12, 'fontweight': 'bold'},
        wedgeprops={'edgecolor': 'black', 'linewidth': 2}
    )
    ax2.set_title('Balanced Values\n(What you could choose)', fontsize=16, fontweight='bold')
    
    fig.suptitle('The Filter Bubble Problem', fontsize=22, fontweight='bold', y=1.02)
    
    fig.text(0.5, -0.05, 
             'Insight: Engagement creates 65% controversy concentration. You can choose balance.',
             ha='center', fontsize=14, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'fig_d_filter_bubble.png', bbox_inches='tight')
    plt.close()
    print("    Saved: fig_d_filter_bubble.png")


def figure_e_headline_distortion():
    """
    Figure E: Headlines Lie About Content
    Shows how headlines underrepresent educational value.
    """
    print("[E] Creating 'Headlines Lie About Content'...")
    
    data = load_json('headline_vs_fulltext.json')
    stats = data['aggregate_stats']
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    values = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    headline_avgs = [stats[v]['headline_avg'] for v in values]
    fulltext_avgs = [stats[v]['fulltext_avg'] for v in values]
    
    x = np.arange(len(values))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, headline_avgs, width, label='Headline Only', 
                   color=COLORS['urgent'], edgecolor='black', linewidth=1.5)
    bars2 = ax.bar(x + width/2, fulltext_avgs, width, label='Full Article', 
                   color=COLORS['optimistic'], edgecolor='black', linewidth=1.5)
    
    ax.set_ylabel('Average Score (%)', fontsize=14)
    ax.set_xticks(x)
    ax.set_xticklabels(values, fontsize=14, fontweight='bold')
    ax.legend(fontsize=12, loc='upper right')
    ax.set_ylim(0, 90)
    
    # Highlight Educational difference
    edu_idx = values.index('Educational')
    diff = fulltext_avgs[edu_idx] - headline_avgs[edu_idx]
    ax.annotate(f'+{diff:.0f}%\nmore!', 
                xy=(edu_idx + width/2, fulltext_avgs[edu_idx]),
                xytext=(edu_idx + 0.6, fulltext_avgs[edu_idx] + 15),
                fontsize=14, fontweight='bold', color=COLORS['optimistic'],
                arrowprops=dict(arrowstyle='->', color=COLORS['optimistic'], lw=2))
    
    ax.set_title('Headlines Hide the Full Story', fontsize=20, fontweight='bold', pad=20)
    
    fig.text(0.5, -0.05, 
             'Insight: Headlines underrepresent educational content by ~10%',
             ha='center', fontsize=14, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / 'fig_e_headline_distortion.png', bbox_inches='tight')
    plt.close()
    print("    Saved: fig_e_headline_distortion.png")


def main():
    """Generate all 5 simple insight figures."""
    print("=" * 60)
    print("GENERATING SIMPLE INSIGHT FIGURES")
    print("=" * 60)
    print(f"\nOutput: {OUTPUT_DIR}\n")
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    figure_a_ai_news_perception()
    figure_b_ranking_swings()
    figure_c_feed_difference()
    figure_d_filter_bubble()
    figure_e_headline_distortion()
    
    print("\n" + "=" * 60)
    print("ALL SIMPLE FIGURES GENERATED!")
    print("=" * 60)
    print("\nFigures created:")
    print("  A. fig_a_ai_news_perception.png  - AI bias in news")
    print("  B. fig_b_ranking_swings.png      - Ranking changes")
    print("  C. fig_c_feed_difference.png     - Feed diversity")
    print("  D. fig_d_filter_bubble.png       - Bubble comparison")
    print("  E. fig_e_headline_distortion.png - Headline lies")


if __name__ == "__main__":
    main()

