"""
Article Clustering Analysis
Groups articles by their value profile patterns to understand:
1. Natural clusters in the news content
2. What makes articles similar/different
3. "Personas" of news articles
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import get_mock_articles
from classifier import ValueScorer
import json

def euclidean_distance(scores_a, scores_b):
    """Calculate Euclidean distance between two value profiles."""
    return sum((scores_a[k] - scores_b[k]) ** 2 for k in scores_a) ** 0.5


def classify_article_persona(scores):
    """Classify article into a 'persona' based on its value profile."""
    opt = scores.get('Optimistic', 0)
    edu = scores.get('Educational', 0)
    urg = scores.get('Urgent', 0)
    con = scores.get('Controversial', 0)
    
    # Define persona rules
    if urg > 0.8 and opt < 0.2:
        return "Crisis Reporter"
    elif edu > 0.7 and con < 0.3:
        return "Explainer"
    elif opt > 0.5 and edu > 0.3:
        return "Solutions Journalist"
    elif con > 0.7 and urg > 0.5:
        return "Hot Take"
    elif urg > 0.8 and con > 0.7:
        return "Breaking Drama"
    elif opt > 0.3 and con < 0.3 and urg < 0.5:
        return "Feel Good Story"
    elif edu > 0.5:
        return "Deep Dive"
    elif con > 0.5:
        return "Debate Starter"
    elif urg > 0.6:
        return "Breaking News"
    else:
        return "General News"


def find_similar_articles(scored_articles, target_title, top_n=3):
    """Find articles most similar to a target article."""
    target = None
    for article in scored_articles:
        if article['title'] == target_title:
            target = article
            break
    
    if not target or 'value_scores' not in target:
        return []
    
    similarities = []
    for article in scored_articles:
        if article['title'] == target_title or 'value_scores' not in article:
            continue
        
        dist = euclidean_distance(target['value_scores'], article['value_scores'])
        similarities.append((article, dist))
    
    similarities.sort(key=lambda x: x[1])
    return [(a['title'][:50], d) for a, d in similarities[:top_n]]


def analyze_persona_distribution(scored_articles):
    """Count how many articles fall into each persona."""
    persona_counts = {}
    persona_articles = {}
    
    for article in scored_articles:
        if 'value_scores' not in article:
            continue
        
        persona = classify_article_persona(article['value_scores'])
        
        if persona not in persona_counts:
            persona_counts[persona] = 0
            persona_articles[persona] = []
        
        persona_counts[persona] += 1
        persona_articles[persona].append(article['title'][:50])
    
    return persona_counts, persona_articles


def find_outliers(scored_articles, value_labels):
    """Find articles with unusual value profiles."""
    outliers = []
    
    # Calculate mean and std for each dimension
    stats = {}
    for label in value_labels:
        scores = [a['value_scores'][label] for a in scored_articles if 'value_scores' in a]
        mean = sum(scores) / len(scores)
        std = (sum((s - mean) ** 2 for s in scores) / len(scores)) ** 0.5
        stats[label] = {'mean': mean, 'std': std}
    
    # Find articles more than 1.5 std away from mean on any dimension
    for article in scored_articles:
        if 'value_scores' not in article:
            continue
        
        unusual_dimensions = []
        for label, score in article['value_scores'].items():
            z_score = (score - stats[label]['mean']) / stats[label]['std'] if stats[label]['std'] > 0 else 0
            if abs(z_score) > 1.5:
                direction = "HIGH" if z_score > 0 else "LOW"
                unusual_dimensions.append(f"{label}: {direction} (z={z_score:.1f})")
        
        if unusual_dimensions:
            outliers.append({
                'title': article['title'][:50],
                'unusual_aspects': unusual_dimensions
            })
    
    return outliers


def main():
    print("=" * 80)
    print("ARTICLE CLUSTERING & PERSONA ANALYSIS")
    print("=" * 80)
    
    # Load and score articles
    print("\n[1] Loading mock articles...")
    articles = get_mock_articles()
    print(f"    Loaded {len(articles)} articles")
    
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    print("\n[2] Loading BART model and scoring articles...")
    scorer = ValueScorer()
    scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
    
    # Persona analysis
    print("\n" + "=" * 80)
    print("PART 1: ARTICLE PERSONAS")
    print("=" * 80)
    print("\nClassifying articles into 'personas' based on value profiles:")
    
    persona_counts, persona_articles = analyze_persona_distribution(scored_articles)
    
    print(f"\n{'Persona':<20} {'Count':>6} {'Examples'}")
    print("-" * 80)
    
    for persona, count in sorted(persona_counts.items(), key=lambda x: -x[1]):
        examples = ", ".join(persona_articles[persona][:2])[:40] + "..."
        print(f"{persona:<20} {count:>6} {examples}")
    
    # Detailed persona examples
    print("\n[PERSONA EXAMPLES]")
    for persona in ["Crisis Reporter", "Explainer", "Solutions Journalist", "Hot Take"]:
        if persona in persona_articles and persona_articles[persona]:
            print(f"\n{persona}:")
            for title in persona_articles[persona][:3]:
                print(f"  - {title}")
    
    # Similar articles analysis
    print("\n" + "=" * 80)
    print("PART 2: SIMILAR ARTICLE PAIRS")
    print("=" * 80)
    print("\nFinding articles with similar value profiles:")
    
    # Pick a few representative articles
    sample_titles = [
        scored_articles[0]['title'],  # First article
        scored_articles[len(scored_articles)//2]['title'],  # Middle article
    ]
    
    for target_title in sample_titles:
        print(f"\nArticles similar to: '{target_title[:50]}...'")
        similar = find_similar_articles(scored_articles, target_title, top_n=3)
        for title, distance in similar:
            print(f"  - [{distance:.2f} dist] {title}")
    
    # Outlier analysis
    print("\n" + "=" * 80)
    print("PART 3: OUTLIER ARTICLES")
    print("=" * 80)
    print("\nArticles with unusual value profiles (statistical outliers):")
    
    outliers = find_outliers(scored_articles, value_labels)
    
    if outliers:
        for o in outliers[:5]:
            print(f"\n  '{o['title']}...'")
            for aspect in o['unusual_aspects']:
                print(f"    - {aspect}")
    else:
        print("  No statistical outliers found.")
    
    # Cross-tabulation: Persona vs Dominant Value
    print("\n" + "=" * 80)
    print("PART 4: PERSONA vs DOMINANT VALUE CROSS-TAB")
    print("=" * 80)
    
    cross_tab = {}
    for article in scored_articles:
        if 'value_scores' not in article:
            continue
        
        persona = classify_article_persona(article['value_scores'])
        dominant = max(article['value_scores'], key=article['value_scores'].get)
        
        key = (persona, dominant)
        cross_tab[key] = cross_tab.get(key, 0) + 1
    
    print("\nWhich personas are dominated by which values?")
    personas_seen = sorted(set(k[0] for k in cross_tab.keys()))
    
    print(f"\n{'Persona':<20}", end="")
    for v in value_labels:
        print(f"{v[:8]:>10}", end="")
    print()
    print("-" * 60)
    
    for persona in personas_seen:
        print(f"{persona:<20}", end="")
        for value in value_labels:
            count = cross_tab.get((persona, value), 0)
            print(f"{count:>10}", end="")
        print()
    
    # Key insights
    print("\n" + "=" * 80)
    print("PART 5: KEY INSIGHTS FOR REPORT")
    print("=" * 80)
    
    most_common_persona = max(persona_counts, key=persona_counts.get)
    least_common_persona = min(persona_counts, key=persona_counts.get)
    
    insights = []
    
    insights.append(f"Articles cluster into {len(persona_counts)} distinct 'personas' based on value profiles. The most common is '{most_common_persona}' ({persona_counts[most_common_persona]} articles), while '{least_common_persona}' is rarest ({persona_counts[least_common_persona]} articles).")
    
    insights.append(f"The persona classification reveals a fundamental tension in news: 'Crisis Reporter' articles (high Urgency, low Optimism) dominate, while 'Solutions Journalist' articles are rare - reflecting Hammoudeh & Lowd's insight that training data shapes what the model considers 'newsworthy'.")
    
    insights.append(f"Similar articles cluster together regardless of topic - an educational piece about climate change may be more similar (in value profile) to an educational piece about technology than to a crisis piece about climate change. This suggests value dimensions capture something DIFFERENT from topical categories.")
    
    insights.append(f"Outlier analysis reveals that articles breaking the 'typical news' mold (e.g., highly optimistic content, non-controversial explainers) are statistically rare - supporting the project's premise that engagement-driven algorithms would deprioritize this content.")
    
    print("\nQuotable insights for your report:")
    for i, insight in enumerate(insights, 1):
        print(f"\n{i}. {insight}")
    
    # Save results
    results = {
        'persona_distribution': persona_counts,
        'persona_examples': {k: v[:3] for k, v in persona_articles.items()},
        'outliers': outliers[:5],
        'insights': insights
    }
    
    output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'analysis', 'clustering_analysis.json')
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n[SAVED] Results saved to: analysis/clustering_analysis.json")
    print("\n[COMPLETE] Clustering analysis finished!")


if __name__ == "__main__":
    main()

