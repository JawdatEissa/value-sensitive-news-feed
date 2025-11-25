"""
Analysis A Enhanced: Ghost Data Deep Dive
==========================================
Goes deeper into the 72% invisible articles to find patterns:
- Which TOPICS are most invisible?
- WHY are certain articles invisible? (score profile analysis)
- What VALUE COMBINATIONS make articles visible vs invisible?

OUTPUT:
- Console detailed breakdown
- reports/figures/analysis_a_ghost_data_enhanced.png (Multi-panel)
- analysis/ghost_data_enhanced.json
"""

import json
import random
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


def run_analysis():
    """Run enhanced ghost data analysis."""
    print("=" * 70)
    print("ANALYSIS A ENHANCED: GHOST DATA DEEP DIVE")
    print("=" * 70)
    
    scored_data, ghost_data = load_data()
    articles = scored_data['articles']
    ghost_articles = ghost_data['ghost_articles']
    visible_count = ghost_data['summary']['visible_count']
    
    # Get visible article indices
    ghost_indices = set(g['index'] for g in ghost_articles)
    visible_indices = set(range(len(articles))) - ghost_indices
    
    # =========================================
    # ANALYSIS 1: Topic Breakdown
    # =========================================
    print("\n" + "=" * 70)
    print("1. GHOST ARTICLES BY TOPIC")
    print("=" * 70)
    
    topic_stats = defaultdict(lambda: {'total': 0, 'ghost': 0, 'visible': 0})
    
    for i, article in enumerate(articles):
        topic = article.get('topic_query', 'unknown').replace('_', ' ').title()
        topic_stats[topic]['total'] += 1
        if i in ghost_indices:
            topic_stats[topic]['ghost'] += 1
        else:
            topic_stats[topic]['visible'] += 1
    
    # Calculate ghost percentage per topic
    topic_ghost_pct = {}
    for topic, stats in topic_stats.items():
        stats['ghost_pct'] = round(stats['ghost'] / stats['total'] * 100, 1)
        topic_ghost_pct[topic] = stats['ghost_pct']
    
    # Sort by ghost percentage (most invisible first)
    sorted_topics = sorted(topic_stats.items(), key=lambda x: -x[1]['ghost_pct'])
    
    print(f"\n{'Topic':<25} {'Total':>8} {'Visible':>10} {'Ghost':>8} {'Ghost %':>10}")
    print("-" * 70)
    for topic, stats in sorted_topics:
        print(f"{topic:<25} {stats['total']:>8} {stats['visible']:>10} {stats['ghost']:>8} {stats['ghost_pct']:>9.1f}%")
    
    # Find most and least invisible topics
    most_invisible = sorted_topics[0]
    least_invisible = sorted_topics[-1]
    
    print(f"\n[INSIGHT] Most Invisible Topic: {most_invisible[0]} ({most_invisible[1]['ghost_pct']}% hidden)")
    print(f"[INSIGHT] Most Visible Topic: {least_invisible[0]} ({100-least_invisible[1]['ghost_pct']:.1f}% visible)")
    
    # =========================================
    # ANALYSIS 2: Score Profile Comparison
    # =========================================
    print("\n" + "=" * 70)
    print("2. SCORE PROFILES: VISIBLE vs GHOST ARTICLES")
    print("=" * 70)
    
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
    
    print(f"\n{'Dimension':<15} {'Visible Avg':>12} {'Ghost Avg':>12} {'Difference':>12} {'Insight':<25}")
    print("-" * 70)
    
    score_diffs = {}
    for dim in dimensions:
        vis_avg = np.mean(visible_scores[dim])
        gho_avg = np.mean(ghost_scores[dim])
        diff = vis_avg - gho_avg
        score_diffs[dim] = diff
        
        insight = ""
        if diff > 5:
            insight = "Visible articles HIGHER"
        elif diff < -5:
            insight = "Ghost articles HIGHER"
        else:
            insight = "Similar"
        
        print(f"{dim:<15} {vis_avg:>11.1f}% {gho_avg:>11.1f}% {diff:>+11.1f}% {insight:<25}")
    
    # =========================================
    # ANALYSIS 3: Why Are Articles Invisible?
    # =========================================
    print("\n" + "=" * 70)
    print("3. WHY ARE ARTICLES INVISIBLE?")
    print("=" * 70)
    
    # Categorize ghost articles by their score pattern
    categories = {
        'mediocre_all': [],      # No standout scores
        'high_controversial': [], # High controversial but nothing else
        'high_urgent': [],        # High urgent only
        'balanced_moderate': [],  # All dimensions moderate
        'low_educational': [],    # Low educational despite high others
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
    
    print("\nGhost Article Categories:")
    print("-" * 70)
    category_names = {
        'mediocre_all': 'Mediocre on ALL dimensions (max < 50%)',
        'high_controversial': 'High Controversial, low everything else',
        'high_urgent': 'High Urgent, low everything else',
        'low_educational': 'Very low Educational value',
        'balanced_moderate': 'Other patterns (moderate across board)',
    }
    
    for key, name in category_names.items():
        count = len(categories[key])
        pct = count / len(ghost_articles) * 100
        print(f"  {name}: {count} articles ({pct:.1f}%)")
    
    # =========================================
    # ANALYSIS 4: Specific Hidden Gems
    # =========================================
    print("\n" + "=" * 70)
    print("4. HIDDEN GEMS: HIGH-QUALITY GHOST ARTICLES")
    print("=" * 70)
    
    # Find ghost articles that SHOULD be visible (high on Optimistic or Educational)
    hidden_gems = []
    for ghost in ghost_articles:
        scores = ghost['raw_scores']
        opt = scores.get('Optimistic', 0)
        edu = scores.get('Educational', 0)
        
        if opt > 30 or edu > 30:  # Higher than average for these dimensions
            hidden_gems.append({
                'title': ghost['title'],
                'topic': ghost['topic'],
                'optimistic': opt,
                'educational': edu,
                'reason': 'High Optimistic' if opt > edu else 'High Educational'
            })
    
    hidden_gems.sort(key=lambda x: max(x['optimistic'], x['educational']), reverse=True)
    
    print(f"\nFound {len(hidden_gems)} 'hidden gems' with above-average positive values:")
    print("-" * 70)
    for i, gem in enumerate(hidden_gems[:10], 1):
        print(f"\n{i}. [{gem['topic']}] {gem['title'][:60]}...")
        print(f"   Optimistic: {gem['optimistic']:.1f}% | Educational: {gem['educational']:.1f}%")
        print(f"   Why hidden: {gem['reason']} but still outcompeted by extreme scorers")
    
    # =========================================
    # CREATE ENHANCED FIGURE
    # =========================================
    print("\n[Generating enhanced figure...]")
    
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    # Panel A: Ghost % by Topic
    ax1 = axes[0, 0]
    topics = [t[0] for t in sorted_topics]
    ghost_pcts = [t[1]['ghost_pct'] for t in sorted_topics]
    colors = ['#F44336' if p > 75 else '#FF9800' if p > 60 else '#4CAF50' for p in ghost_pcts]
    
    bars = ax1.barh(topics, ghost_pcts, color=colors, edgecolor='black', linewidth=1)
    ax1.set_xlabel('Ghost Article %', fontsize=12, fontweight='bold')
    ax1.set_title('Panel A: Which Topics Are Most Invisible?', fontsize=14, fontweight='bold')
    ax1.set_xlim(0, 100)
    ax1.axvline(x=72.4, color='red', linestyle='--', linewidth=2, label='Overall Average (72%)')
    ax1.legend(loc='lower right')
    
    for bar, pct in zip(bars, ghost_pcts):
        ax1.text(pct + 2, bar.get_y() + bar.get_height()/2, f'{pct:.0f}%',
                va='center', fontsize=11, fontweight='bold')
    
    ax1.invert_yaxis()
    
    # Panel B: Score Comparison (Visible vs Ghost)
    ax2 = axes[0, 1]
    x = np.arange(len(dimensions))
    width = 0.35
    
    vis_avgs = [np.mean(visible_scores[d]) for d in dimensions]
    gho_avgs = [np.mean(ghost_scores[d]) for d in dimensions]
    
    bars1 = ax2.bar(x - width/2, vis_avgs, width, label='Visible Articles', 
                    color='#4CAF50', edgecolor='black')
    bars2 = ax2.bar(x + width/2, gho_avgs, width, label='Ghost Articles', 
                    color='#9E9E9E', edgecolor='black')
    
    ax2.set_ylabel('Average Score (%)', fontsize=12, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(dimensions, fontsize=11, fontweight='bold')
    ax2.set_title('Panel B: Score Profiles - What Makes Articles Visible?', fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.set_ylim(0, 100)
    
    # Panel C: Ghost Category Breakdown
    ax3 = axes[1, 0]
    cat_labels = ['Mediocre\n(max<50%)', 'High\nControversial', 'High\nUrgent', 
                  'Low\nEducational', 'Other\nPatterns']
    cat_sizes = [len(categories[k]) for k in ['mediocre_all', 'high_controversial', 
                                               'high_urgent', 'low_educational', 'balanced_moderate']]
    cat_colors = ['#9E9E9E', '#F44336', '#FF9800', '#2196F3', '#9C27B0']
    
    wedges, texts, autotexts = ax3.pie(cat_sizes, labels=cat_labels, colors=cat_colors,
                                        autopct='%1.0f%%', startangle=90,
                                        textprops={'fontsize': 10},
                                        wedgeprops={'edgecolor': 'black', 'linewidth': 1})
    ax3.set_title('Panel C: Why Are 181 Articles Invisible?', fontsize=14, fontweight='bold')
    
    # Panel D: Hidden Gems Highlight
    ax4 = axes[1, 1]
    if hidden_gems:
        gem_titles = [g['title'][:30] + '...' for g in hidden_gems[:8]]
        gem_opt = [g['optimistic'] for g in hidden_gems[:8]]
        gem_edu = [g['educational'] for g in hidden_gems[:8]]
        
        y_pos = np.arange(len(gem_titles))
        
        ax4.barh(y_pos - 0.2, gem_opt, 0.4, label='Optimistic', color='#4CAF50', edgecolor='black')
        ax4.barh(y_pos + 0.2, gem_edu, 0.4, label='Educational', color='#2196F3', edgecolor='black')
        
        ax4.set_yticks(y_pos)
        ax4.set_yticklabels(gem_titles, fontsize=9)
        ax4.set_xlabel('Score (%)', fontsize=12, fontweight='bold')
        ax4.set_title('Panel D: Hidden Gems - High-Value Articles Never Shown', fontsize=14, fontweight='bold')
        ax4.legend(loc='lower right')
        ax4.invert_yaxis()
    
    fig.suptitle('Ghost Data Deep Dive: Understanding the 72% Invisible Articles', 
                 fontsize=18, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a_ghost_data_enhanced.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: reports/figures/analysis_a_ghost_data_enhanced.png")
    
    # Save enhanced JSON
    results = {
        'topic_breakdown': {topic: stats for topic, stats in sorted_topics},
        'most_invisible_topic': {'name': most_invisible[0], 'ghost_pct': most_invisible[1]['ghost_pct']},
        'most_visible_topic': {'name': least_invisible[0], 'visible_pct': 100 - least_invisible[1]['ghost_pct']},
        'score_profile_comparison': {
            'visible_averages': {d: round(np.mean(visible_scores[d]), 1) for d in dimensions},
            'ghost_averages': {d: round(np.mean(ghost_scores[d]), 1) for d in dimensions},
            'differences': {d: round(score_diffs[d], 1) for d in dimensions}
        },
        'ghost_categories': {name: len(articles) for name, articles in categories.items()},
        'hidden_gems_count': len(hidden_gems),
        'hidden_gems_sample': hidden_gems[:10],
        'key_insights': [
            f"Most invisible topic: {most_invisible[0]} ({most_invisible[1]['ghost_pct']}% hidden)",
            f"Most visible topic: {least_invisible[0]} ({100-least_invisible[1]['ghost_pct']:.1f}% visible)",
            f"Visible articles score {score_diffs['Educational']:.1f}% higher on Educational",
            f"{len(hidden_gems)} 'hidden gem' articles with high positive values never appear"
        ]
    }
    
    with open(ANALYSIS_DIR / 'ghost_data_enhanced.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"  Saved: analysis/ghost_data_enhanced.json")
    
    print("\n" + "=" * 70)
    print("KEY INSIGHTS SUMMARY")
    print("=" * 70)
    for insight in results['key_insights']:
        print(f"  * {insight}")
    
    print("\n" + "=" * 70)
    print("ANALYSIS COMPLETE")
    print("=" * 70)
    
    return results


if __name__ == "__main__":
    run_analysis()

