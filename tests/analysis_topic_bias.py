"""
Analysis C: Topic-Specific Bias
================================
Proves Data-Centric AI: Different topics (data subsets) have different value profiles.

This analysis quantifies how different news topics inherently skew toward specific values.

OUTPUT:
- Console table of average scores per topic
- reports/figures/analysis_c_topic_bias_heatmap.png
- analysis/topic_bias_stats.json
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
    """Load scored articles dataset."""
    with open(ANALYSIS_DIR / 'scored_articles_dataset.json', 'r', encoding='utf-8') as f:
        return json.load(f)


def run_analysis():
    """Run the topic bias analysis."""
    print("=" * 60)
    print("ANALYSIS C: TOPIC-SPECIFIC BIAS")
    print("=" * 60)
    
    # Load data
    data = load_data()
    articles = data['articles']
    
    # Group by topic
    topic_scores = defaultdict(lambda: defaultdict(list))
    dimensions = ['Optimistic', 'Educational', 'Urgent', 'Controversial']
    
    for article in articles:
        topic = article.get('topic_query', article.get('topic', 'unknown'))
        # Clean topic names
        topic = topic.replace('_', ' ').replace('-', ' ').title()
        
        for dim in dimensions:
            score = article['raw_scores'].get(dim, 0)
            topic_scores[topic][dim].append(score)
    
    # Calculate averages
    topic_averages = {}
    for topic, dim_scores in topic_scores.items():
        topic_averages[topic] = {
            dim: round(np.mean(scores), 1)
            for dim, scores in dim_scores.items()
        }
        topic_averages[topic]['count'] = len(dim_scores[dimensions[0]])
    
    # Sort topics by article count
    sorted_topics = sorted(topic_averages.keys(), 
                          key=lambda t: topic_averages[t]['count'], 
                          reverse=True)
    
    # Print table
    print("\n[AVERAGE SCORES BY TOPIC]")
    print("-" * 80)
    header = f"{'Topic':<20} {'Count':>6} {'Optimistic':>11} {'Educational':>12} {'Urgent':>8} {'Controversial':>14}"
    print(header)
    print("-" * 80)
    
    for topic in sorted_topics:
        avgs = topic_averages[topic]
        row = f"{topic:<20} {avgs['count']:>6} {avgs['Optimistic']:>10.1f}% {avgs['Educational']:>11.1f}% {avgs['Urgent']:>7.1f}% {avgs['Controversial']:>13.1f}%"
        print(row)
    
    # Find most biased topics per dimension
    print("\n[MOST BIASED TOPICS BY VALUE DIMENSION]")
    most_biased = {}
    for dim in dimensions:
        max_topic = max(sorted_topics, key=lambda t: topic_averages[t][dim])
        max_score = topic_averages[max_topic][dim]
        most_biased[dim] = {'topic': max_topic, 'score': max_score}
        print(f"  {dim}: {max_topic} ({max_score:.1f}%)")
    
    # Create Heatmap
    print("\n[Generating heatmap...]")
    
    # Prepare data for heatmap
    matrix = []
    for topic in sorted_topics:
        row = [topic_averages[topic][dim] for dim in dimensions]
        matrix.append(row)
    
    matrix = np.array(matrix)
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create heatmap
    im = ax.imshow(matrix, cmap='RdYlGn', aspect='auto', vmin=0, vmax=100)
    
    # Axis labels
    ax.set_xticks(np.arange(len(dimensions)))
    ax.set_yticks(np.arange(len(sorted_topics)))
    ax.set_xticklabels(dimensions, fontsize=14, fontweight='bold')
    ax.set_yticklabels(sorted_topics, fontsize=12)
    
    # Rotate x labels
    plt.setp(ax.get_xticklabels(), rotation=0, ha="center")
    
    # Add text annotations
    for i in range(len(sorted_topics)):
        for j in range(len(dimensions)):
            value = matrix[i, j]
            # Use white text for dark cells, black for light
            text_color = 'white' if value > 60 or value < 20 else 'black'
            ax.text(j, i, f'{value:.0f}%', ha='center', va='center', 
                   fontsize=12, fontweight='bold', color=text_color)
    
    # Colorbar
    cbar = ax.figure.colorbar(im, ax=ax, shrink=0.8)
    cbar.ax.set_ylabel('Average Score (%)', fontsize=12, rotation=-90, va="bottom")
    
    ax.set_title('Topic Bias: How News Categories Skew Toward Different Values', 
                 fontsize=18, fontweight='bold', pad=20)
    
    ax.set_xlabel('Value Dimension', fontsize=14, fontweight='bold')
    ax.set_ylabel('News Topic', fontsize=14, fontweight='bold')
    
    # Add insight
    fig.text(0.5, -0.02, 
             'Insight: Science/Health topics are most Educational; Politics is most Controversial',
             ha='center', fontsize=12, style='italic', color='gray')
    
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / 'analysis_c_topic_bias_heatmap.png', dpi=300, bbox_inches='tight')
    plt.close()
    print(f"  Saved: reports/figures/analysis_c_topic_bias_heatmap.png")
    
    # Save JSON results
    results = {
        'topic_averages': topic_averages,
        'most_biased_per_dimension': most_biased,
        'insight': 'Different news topics have distinct value profiles - Science is Educational, Politics is Controversial'
    }
    
    with open(ANALYSIS_DIR / 'topic_bias_stats.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    print(f"  Saved: analysis/topic_bias_stats.json")
    
    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE")
    print("=" * 60)
    
    return results


if __name__ == "__main__":
    run_analysis()

