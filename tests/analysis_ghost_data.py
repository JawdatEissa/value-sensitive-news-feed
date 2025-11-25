"""
Analysis A: Ghost Data (Invisible Articles)
============================================
Proves Data Cascades: Some data is technically available but algorithmically invisible.

This analysis determines what percentage of articles NEVER appear in Top 10 results,
regardless of how users configure their value sliders.

OUTPUT:
- Console statistics
- reports/figures/analysis_a_ghost_data.png (Pie chart)
- analysis/ghost_data_stats.json (Detailed results)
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

# Ensure output directories exist
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


def load_data():
    """Load scored articles dataset."""
    with open(ANALYSIS_DIR / 'scored_articles_dataset.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def calculate_weighted_score(article, weights):
    """Calculate weighted score for an article given user weights."""
    scores = article['normalized_scores']
    total_weight = sum(weights.values())
    if total_weight == 0:
        return 0
    
    weighted_sum = sum(
        scores.get(dim, 0) * weights.get(dim, 0)
        for dim in weights
    )
    return weighted_sum / total_weight


def generate_user_personas():
    """Generate diverse user persona configurations."""
    personas = []
    dimensions = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    
    # 1. Single value maxed (4 configs)
    for dim in dimensions:
        weights = {d: 0 for d in dimensions}
        weights[dim] = 100
        personas.append(('Single_' + dim, weights))
    
    # 2. Pairs maxed (6 configs)
    for i, dim1 in enumerate(dimensions):
        for dim2 in dimensions[i+1:]:
            weights = {d: 0 for d in dimensions}
            weights[dim1] = 100
            weights[dim2] = 100
            personas.append((f'Pair_{dim1}_{dim2}', weights))
    
    # 3. Triple values (4 configs)
    for excluded in dimensions:
        weights = {d: 100 for d in dimensions}
        weights[excluded] = 0
        personas.append((f'Triple_Exclude_{excluded}', weights))
    
    # 4. Balanced
    personas.append(('Balanced', {d: 50 for d in dimensions}))
    
    # 5. Preset configurations
    personas.append(('Morning_Motivation', {'Optimistic': 90, 'Educational': 70, 'Urgent': 10, 'Controversial': 10}))
    personas.append(('Lifelong_Learner', {'Optimistic': 50, 'Educational': 100, 'Urgent': 20, 'Controversial': 30}))
    personas.append(('Breaking_News', {'Optimistic': 10, 'Educational': 30, 'Urgent': 100, 'Controversial': 50}))
    personas.append(('Debate_Club', {'Optimistic': 20, 'Educational': 60, 'Urgent': 40, 'Controversial': 100}))
    
    # 6. Random configurations (1000 simulations)
    random.seed(42)  # Reproducibility
    for i in range(1000):
        weights = {d: random.randint(0, 100) for d in dimensions}
        personas.append((f'Random_{i}', weights))
    
    return personas


def run_analysis():
    """Run the ghost data analysis."""
    print("=" * 60)
    print("ANALYSIS A: GHOST DATA (INVISIBLE ARTICLES)")
    print("=" * 60)
    
    # Load data
    data = load_data()
    articles = data['articles']
    total_articles = len(articles)
    
    print(f"\nDataset: {total_articles} articles")
    
    # Generate personas
    personas = generate_user_personas()
    print(f"Testing {len(personas)} different user configurations...")
    
    # Track which articles appear in Top 10
    visible_article_ids = set()
    appearance_counts = defaultdict(int)
    
    # Run simulations
    for persona_name, weights in personas:
        # Score all articles
        scored = []
        for i, article in enumerate(articles):
            score = calculate_weighted_score(article, weights)
            scored.append((i, score, article['title']))
        
        # Sort by score descending
        scored.sort(key=lambda x: -x[1])
        
        # Record top 10
        for rank, (idx, score, title) in enumerate(scored[:10]):
            visible_article_ids.add(idx)
            appearance_counts[idx] += 1
    
    # Calculate statistics
    visible_count = len(visible_article_ids)
    ghost_count = total_articles - visible_count
    ghost_percentage = (ghost_count / total_articles) * 100
    visible_percentage = (visible_count / total_articles) * 100
    
    # Find ghost articles
    ghost_articles = []
    for i, article in enumerate(articles):
        if i not in visible_article_ids:
            ghost_articles.append({
                'index': i,
                'title': article['title'],
                'topic': article.get('topic_query', article.get('topic', 'unknown')),
                'raw_scores': article['raw_scores']
            })
    
    # Find most visible articles
    most_visible = sorted(appearance_counts.items(), key=lambda x: -x[1])[:10]
    most_visible_articles = [
        {
            'title': articles[idx]['title'],
            'appearances': count,
            'percentage': round(count / len(personas) * 100, 1)
        }
        for idx, count in most_visible
    ]
    
    # Print results
    print("\n" + "-" * 60)
    print("RESULTS")
    print("-" * 60)
    print(f"Total Articles:     {total_articles}")
    print(f"Visible Articles:   {visible_count} ({visible_percentage:.1f}%)")
    print(f"Ghost Articles:     {ghost_count} ({ghost_percentage:.1f}%)")
    print(f"Simulations Run:    {len(personas)}")
    
    print("\n[TOP 10 MOST VISIBLE ARTICLES]")
    for i, item in enumerate(most_visible_articles, 1):
        print(f"  {i}. ({item['percentage']}% of configs) {item['title'][:50]}...")
    
    print(f"\n[SAMPLE GHOST ARTICLES] (first 5 of {ghost_count}):")
    for item in ghost_articles[:5]:
        print(f"  - [{item['topic']}] {item['title'][:55]}...")
    
    # Create Pie Chart
    print("\n[Generating figure...]")
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    sizes = [visible_count, ghost_count]
    labels = [f'Visible\n{visible_count} articles\n({visible_percentage:.1f}%)', 
              f'Invisible (Ghost)\n{ghost_count} articles\n({ghost_percentage:.1f}%)']
    colors = ['#4CAF50', '#9E9E9E']
    explode = (0, 0.05)
    
    wedges, texts, autotexts = ax.pie(
        sizes, 
        labels=labels, 
        colors=colors, 
        explode=explode,
        autopct='',
        startangle=90,
        textprops={'fontsize': 14, 'fontweight': 'bold'},
        wedgeprops={'edgecolor': 'black', 'linewidth': 2}
    )
    
    ax.set_title('The Ghost Data Problem\nArticles That Never Appear in Top 10', 
                 fontsize=20, fontweight='bold', pad=20)
    
    # Add insight
    fig.text(0.5, 0.02, 
             f'Insight: {ghost_percentage:.0f}% of articles are algorithmically invisible across 1000+ user configurations',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_a_ghost_data.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: reports/figures/analysis_a_ghost_data.png")
    
    # Save JSON results
    results = {
        'summary': {
            'total_articles': total_articles,
            'visible_count': visible_count,
            'ghost_count': ghost_count,
            'ghost_percentage': round(ghost_percentage, 2),
            'simulations_run': len(personas)
        },
        'most_visible_articles': most_visible_articles,
        'ghost_articles': ghost_articles,
        'insight': f'{ghost_percentage:.0f}% of articles never appear in Top 10, regardless of user settings'
    }
    
    with open(ANALYSIS_DIR / 'ghost_data_stats.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"  Saved: analysis/ghost_data_stats.json")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    
    return results


if __name__ == "__main__":
    run_analysis()

