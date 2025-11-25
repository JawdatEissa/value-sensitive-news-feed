"""
Analysis A Enhanced: Ghost Data - SEPARATE FIGURES
===================================================
Generates 4 separate figures for the ghost data analysis.

OUTPUT:
- reports/figures/analysis_a1_ghost_by_topic.png
- reports/figures/analysis_a2_score_profiles.png
- reports/figures/analysis_a3_why_invisible.png
- reports/figures/analysis_a4_hidden_gems.png
"""

import json
import sys
from pathlib import Path
from collections import defaultdict

sys.path.insert(0, str(Path(__file__).parent.parent))

import matplotlib.pyplot as plt
import numpy as np

# Paths
ANALYSIS_DIR = Path(__file__).parent.parent / 'analysis'
FIGURES_DIR = Path(__file__).parent.parent / 'reports' / 'figures'

FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load scored articles and ghost stats."""
    with open(ANALYSIS_DIR / 'scored_articles_dataset.json', 'r', encoding='utf-8') as f:
        scored = json.load(f)
    with open(ANALYSIS_DIR / 'ghost_data_stats.json', 'r', encoding='utf-8') as f:
        ghost = json.load(f)
    return scored, ghost


def generate_all_figures():
    """Generate all 4 separate figures."""
    print("=" * 60)
    print("GENERATING SEPARATE GHOST DATA FIGURES")
    print("=" * 60)
    
    scored_data, ghost_data = load_data()
    articles = scored_data['articles']
    ghost_articles = ghost_data['ghost_articles']
    
    # Get visible/ghost indices
    ghost_indices = set(g['index'] for g in ghost_articles)
    visible_indices = set(range(len(articles))) - ghost_indices
    
    # Calculate topic stats
    topic_stats = defaultdict(lambda: {'total': 0, 'ghost': 0, 'visible': 0})
    for i, article in enumerate(articles):
        topic = article.get('topic_query', 'unknown').replace('_', ' ').title()
        topic_stats[topic]['total'] += 1
        if i in ghost_indices:
            topic_stats[topic]['ghost'] += 1
        else:
            topic_stats[topic]['visible'] += 1
    
    for topic, stats in topic_stats.items():
        stats['ghost_pct'] = round(stats['ghost'] / stats['total'] * 100, 1)
    
    sorted_topics = sorted(topic_stats.items(), key=lambda x: -x[1]['ghost_pct'])
    
    # Calculate score profiles
    dimensions = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    visible_scores = {d: [] for d in dimensions}
    ghost_scores = {d: [] for d in dimensions}
    
    for i, article in enumerate(articles):
        for dim in dimensions:
            score = article['raw_scores'].get(dim, 0)
            if i in ghost_indices:
                ghost_scores[dim].append(score)
            else:
                visible_scores[dim].append(score)
    
    # Categorize ghost articles
    categories = {
        'mediocre_all': [],
        'high_controversial': [],
        'high_urgent': [],
        'low_educational': [],
        'balanced_moderate': [],
    }
    
    for ghost in ghost_articles:
        scores = ghost['raw_scores']
        opt = scores.get('Optimistic', 0)
        edu = scores.get('Educational', 0)
        urg = scores.get('Urgent', 0)
        con = scores.get('Controversial', 0)
        max_score = max(opt, edu, urg, con)
        
        if max_score < 50:
            categories['mediocre_all'].append(ghost)
        elif con > 70 and opt < 20 and edu < 20:
            categories['high_controversial'].append(ghost)
        elif urg > 70 and opt < 20 and edu < 20:
            categories['high_urgent'].append(ghost)
        elif edu < 10:
            categories['low_educational'].append(ghost)
        else:
            categories['balanced_moderate'].append(ghost)
    
    # Find hidden gems
    hidden_gems = []
    for ghost in ghost_articles:
        scores = ghost['raw_scores']
        opt = scores.get('Optimistic', 0)
        edu = scores.get('Educational', 0)
        if opt > 30 or edu > 30:
            hidden_gems.append({
                'title': ghost['title'],
                'topic': ghost['topic'],
                'optimistic': opt,
                'educational': edu,
            })
    hidden_gems.sort(key=lambda x: max(x['optimistic'], x['educational']), reverse=True)
    
    # =========================================
    # FIGURE A1: Ghost % by Topic
    # =========================================
    print("\n[1/4] Creating: analysis_a1_ghost_by_topic.png")
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    topics = [t[0] for t in sorted_topics]
    ghost_pcts = [t[1]['ghost_pct'] for t in sorted_topics]
    colors = ['#D32F2F' if p > 75 else '#FF9800' if p > 60 else '#4CAF50' for p in ghost_pcts]
    
    bars = ax.barh(topics, ghost_pcts, color=colors, edgecolor='black', linewidth=1.5, height=0.6)
    ax.set_xlabel('Invisible Articles (%)', fontsize=14, fontweight='bold')
    ax.set_title('Which News Topics Are Most Invisible?', fontsize=20, fontweight='bold', pad=20)
    ax.set_xlim(0, 100)
    ax.axvline(x=72.4, color='#333', linestyle='--', linewidth=2, label='Overall Average (72%)')
    ax.legend(loc='lower right', fontsize=12)
    
    for bar, pct in zip(bars, ghost_pcts):
        ax.text(pct + 2, bar.get_y() + bar.get_height()/2, f'{pct:.0f}%',
                va='center', fontsize=14, fontweight='bold')
    
    ax.invert_yaxis()
    
    # Add insight annotation
    fig.text(0.5, -0.05, 
             'Insight: Science Research is 84% invisible, while Education is 80% visible',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a1_ghost_by_topic.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("    Saved!")
    
    # =========================================
    # FIGURE A2: Score Profiles
    # =========================================
    print("[2/4] Creating: analysis_a2_score_profiles.png")
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    x = np.arange(len(dimensions))
    width = 0.35
    
    vis_avgs = [np.mean(visible_scores[d]) for d in dimensions]
    gho_avgs = [np.mean(ghost_scores[d]) for d in dimensions]
    
    bars1 = ax.bar(x - width/2, vis_avgs, width, label='Visible Articles (Top 10)', 
                   color='#4CAF50', edgecolor='black', linewidth=1.5)
    bars2 = ax.bar(x + width/2, gho_avgs, width, label='Ghost Articles (Never Shown)', 
                   color='#9E9E9E', edgecolor='black', linewidth=1.5)
    
    ax.set_ylabel('Average Score (%)', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(dimensions, fontsize=14, fontweight='bold')
    ax.set_title('What Makes Articles Visible vs Invisible?', fontsize=20, fontweight='bold', pad=20)
    ax.legend(fontsize=12, loc='upper left')
    ax.set_ylim(0, 100)
    
    # Add value labels
    for bar in bars1:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
                f'{bar.get_height():.0f}%', ha='center', fontsize=12, fontweight='bold')
    for bar in bars2:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2, 
                f'{bar.get_height():.0f}%', ha='center', fontsize=12, fontweight='bold')
    
    # Highlight Educational difference
    edu_diff = vis_avgs[1] - gho_avgs[1]
    ax.annotate(f'+{edu_diff:.0f}%\ndifference!', 
                xy=(1 - width/2, vis_avgs[1]),
                xytext=(1.5, vis_avgs[1] + 15),
                fontsize=12, fontweight='bold', color='#4CAF50',
                arrowprops=dict(arrowstyle='->', color='#4CAF50', lw=2))
    
    fig.text(0.5, -0.05, 
             'Insight: Visible articles score 27% HIGHER on Educational dimension',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a2_score_profiles.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("    Saved!")
    
    # =========================================
    # FIGURE A3: Why Invisible (Pie)
    # =========================================
    print("[3/4] Creating: analysis_a3_why_invisible.png")
    
    fig, ax = plt.subplots(figsize=(10, 10))
    
    cat_labels = ['One-Dimensional:\nHigh Controversial Only\n(54%)', 
                  'Other Patterns\n(25%)',
                  'One-Dimensional:\nHigh Urgent Only\n(7%)',
                  'Mediocre on ALL\nDimensions\n(7%)',
                  'Very Low\nEducational\n(7%)']
    cat_sizes = [len(categories['high_controversial']), 
                 len(categories['balanced_moderate']),
                 len(categories['high_urgent']),
                 len(categories['mediocre_all']),
                 len(categories['low_educational'])]
    cat_colors = ['#F44336', '#9C27B0', '#FF9800', '#9E9E9E', '#2196F3']
    
    explode = (0.05, 0, 0, 0, 0)  # Explode the largest slice
    
    wedges, texts, autotexts = ax.pie(cat_sizes, labels=cat_labels, colors=cat_colors,
                                       autopct='', startangle=90, explode=explode,
                                       textprops={'fontsize': 11, 'fontweight': 'bold'},
                                       wedgeprops={'edgecolor': 'black', 'linewidth': 2})
    
    ax.set_title('Why Are 181 Articles Invisible?', fontsize=20, fontweight='bold', pad=20)
    
    fig.text(0.5, 0.02, 
             'Insight: 54% of ghost articles are one-dimensional - high Controversial, low everything else',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a3_why_invisible.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("    Saved!")
    
    # =========================================
    # FIGURE A4: Hidden Gems
    # =========================================
    print("[4/4] Creating: analysis_a4_hidden_gems.png")
    
    fig, ax = plt.subplots(figsize=(14, 8))
    
    if hidden_gems:
        gem_titles = [g['title'][:40] + '...' for g in hidden_gems[:10]]
        gem_opt = [g['optimistic'] for g in hidden_gems[:10]]
        gem_edu = [g['educational'] for g in hidden_gems[:10]]
        
        y_pos = np.arange(len(gem_titles))
        
        ax.barh(y_pos - 0.2, gem_opt, 0.4, label='Optimistic Score', 
                color='#4CAF50', edgecolor='black', linewidth=1)
        ax.barh(y_pos + 0.2, gem_edu, 0.4, label='Educational Score', 
                color='#2196F3', edgecolor='black', linewidth=1)
        
        ax.set_yticks(y_pos)
        ax.set_yticklabels(gem_titles, fontsize=11)
        ax.set_xlabel('Score (%)', fontsize=14, fontweight='bold')
        ax.set_title('Hidden Gems: High-Quality Articles That Never Appear', 
                     fontsize=20, fontweight='bold', pad=20)
        ax.legend(loc='lower right', fontsize=12)
        ax.set_xlim(0, 100)
        ax.invert_yaxis()
        
        # Add threshold line
        ax.axvline(x=30, color='red', linestyle='--', linewidth=2, 
                   label='Above-Average Threshold')
    
    fig.text(0.5, -0.05, 
             'Insight: 37 articles with 60%+ Educational value NEVER appear in Top 10',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a4_hidden_gems.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("    Saved!")
    
    print("\n" + "=" * 60)
    print("ALL 4 FIGURES GENERATED!")
    print("=" * 60)
    print("\nFiles created:")
    print("  - analysis_a1_ghost_by_topic.png")
    print("  - analysis_a2_score_profiles.png")
    print("  - analysis_a3_why_invisible.png")
    print("  - analysis_a4_hidden_gems.png")


if __name__ == "__main__":
    generate_all_figures()

