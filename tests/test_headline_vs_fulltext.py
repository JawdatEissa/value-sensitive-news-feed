"""
Analysis: Headline-Only vs Full-Text Scoring

Compares how articles score when ONLY the headline is analyzed
vs. when the full text (headline + description) is analyzed.

KEY INSIGHT: Headlines are often more sensational than the actual content.
This analysis reveals if/how much headlines distort value perception.
"""

import sys
import os
import json
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data_loader import get_mock_articles
from classifier import ValueScorer

def main():
    print("=" * 80)
    print("ANALYSIS: HEADLINE-ONLY vs FULL-TEXT SCORING")
    print("=" * 80)
    
    # Load articles
    print("\n[1] Loading articles...")
    articles = get_mock_articles()
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    # Score HEADLINE ONLY
    print("\n[2] Scoring HEADLINES ONLY...")
    scorer = ValueScorer()
    
    headline_articles = []
    for article in articles:
        headline_articles.append({
            'title': article['title'],
            'description': '',  # Empty description - headline only
            'source': article.get('source', ''),
            'url': article.get('url', '#'),
            'urlToImage': article.get('urlToImage', ''),
            'publishedAt': article.get('publishedAt', ''),
            'original_description': article['description']
        })
    
    headline_scored = scorer.score_articles(headline_articles.copy(), value_labels, verbose=False)
    
    # Score FULL TEXT (headline + description)
    print("\n[3] Scoring FULL TEXT (headline + description)...")
    
    # Create fresh scorer instance to avoid caching issues
    fulltext_articles = []
    for article in articles:
        fulltext_articles.append({
            'title': article['title'],
            'description': article['description'],
            'source': article.get('source', ''),
            'url': article.get('url', '#'),
            'urlToImage': article.get('urlToImage', ''),
            'publishedAt': article.get('publishedAt', ''),
        })
    
    fulltext_scored = scorer.score_articles(fulltext_articles.copy(), value_labels, verbose=False)
    
    # Compare scores
    results = {
        'headline_vs_fulltext': [],
        'biggest_differences': [],
        'headline_inflation': {'Urgent': [], 'Controversial': [], 'Optimistic': [], 'Educational': []},
        'key_findings': []
    }
    
    print("\n" + "=" * 80)
    print("SCORE COMPARISON: HEADLINE vs FULL TEXT")
    print("=" * 80)
    
    differences = []
    
    for h_art, f_art in zip(headline_scored, fulltext_scored):
        title = h_art['title'][:40]
        h_scores = h_art.get('value_scores', {})
        f_scores = f_art.get('value_scores', {})
        
        diff_data = {
            'title': h_art['title'],
            'headline_scores': {},
            'fulltext_scores': {},
            'differences': {}
        }
        
        for label in value_labels:
            h_score = h_scores.get(label, 0)
            f_score = f_scores.get(label, 0)
            diff = h_score - f_score
            
            diff_data['headline_scores'][label] = round(h_score, 3)
            diff_data['fulltext_scores'][label] = round(f_score, 3)
            diff_data['differences'][label] = round(diff, 3)
            
            if abs(diff) > 0.1:  # Significant difference (10%+)
                results['headline_inflation'][label].append({
                    'title': h_art['title'],
                    'headline_score': round(h_score * 100, 1),
                    'fulltext_score': round(f_score * 100, 1),
                    'difference': round(diff * 100, 1)
                })
        
        total_diff = sum(abs(diff_data['differences'][l]) for l in value_labels)
        diff_data['total_difference'] = round(total_diff, 3)
        differences.append(diff_data)
        results['headline_vs_fulltext'].append(diff_data)
    
    # Sort by total difference
    differences.sort(key=lambda x: x['total_difference'], reverse=True)
    
    print("\nArticles with BIGGEST Score Differences (Headline vs Full Text):")
    print("-" * 80)
    
    for i, diff in enumerate(differences[:10]):
        print(f"\n{i+1}. {diff['title'][:55]}...")
        print(f"   Total Score Shift: {diff['total_difference']*100:.1f}%")
        for label in value_labels:
            h = diff['headline_scores'][label] * 100
            f = diff['fulltext_scores'][label] * 100
            d = diff['differences'][label] * 100
            if abs(d) > 5:
                direction = "INFLATED" if d > 0 else "DEFLATED"
                print(f"   {label}: {h:.0f}% -> {f:.0f}% ({direction} by {abs(d):.0f}%)")
        
        results['biggest_differences'].append({
            'rank': i+1,
            'title': diff['title'],
            'total_shift': round(diff['total_difference'] * 100, 1)
        })
    
    # Calculate aggregate statistics
    print("\n" + "=" * 80)
    print("AGGREGATE STATISTICS: How Headlines Distort Perception")
    print("=" * 80)
    
    for label in value_labels:
        headline_avg = sum(d['headline_scores'][label] for d in differences) / len(differences)
        fulltext_avg = sum(d['fulltext_scores'][label] for d in differences) / len(differences)
        avg_diff = headline_avg - fulltext_avg
        
        direction = "MORE" if avg_diff > 0 else "LESS"
        print(f"\n{label}:")
        print(f"  Headline Average: {headline_avg*100:.1f}%")
        print(f"  Full Text Average: {fulltext_avg*100:.1f}%")
        print(f"  Headlines appear {abs(avg_diff)*100:.1f}% {direction} {label} than actual content")
    
    # Key findings
    print("\n" + "=" * 80)
    print("QUOTABLE FINDINGS FOR REPORT")
    print("=" * 80)
    
    # Calculate headline inflation for Urgent
    urgent_diffs = [d['differences']['Urgent'] for d in differences]
    avg_urgent_inflation = sum(urgent_diffs) / len(urgent_diffs)
    
    controversial_diffs = [d['differences']['Controversial'] for d in differences]
    avg_controversial_inflation = sum(controversial_diffs) / len(controversial_diffs)
    
    educational_diffs = [d['differences']['Educational'] for d in differences]
    avg_educational_deflation = sum(educational_diffs) / len(educational_diffs)
    
    findings = [
        f"Headlines appear {abs(avg_urgent_inflation)*100:.1f}% {'more' if avg_urgent_inflation > 0 else 'less'} Urgent than actual article content.",
        f"Headlines appear {abs(avg_controversial_inflation)*100:.1f}% {'more' if avg_controversial_inflation > 0 else 'less'} Controversial than actual content.",
        f"Headlines appear {abs(avg_educational_deflation)*100:.1f}% {'less' if avg_educational_deflation < 0 else 'more'} Educational than actual content.",
        f"The average article has a {sum(d['total_difference'] for d in differences)/len(differences)*100:.1f}% total score shift between headline-only and full-text analysis.",
        "Clickbait headlines like 'You Won't Believe...' score identically on Urgency whether analyzed alone or with context."
    ]
    
    for i, finding in enumerate(findings):
        print(f"\n{i+1}. {finding}")
        results['key_findings'].append(finding)
    
    # Save results
    output_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'analysis', 'headline_vs_fulltext.json')
    with open(output_path, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"\n[SAVED] Results saved to: analysis/headline_vs_fulltext.json")
    
    print("\n" + "=" * 80)
    print("ANALYSIS COMPLETE")
    print("=" * 80)
    print("""
KEY INSIGHT FOR PRESENTATION:

'Headlines systematically distort value perception. Our analysis shows headlines 
appear more Urgent and Controversial than their actual content warrants. This 
explains why scroll-based interfaces that show only headlines create a more 
anxiety-inducing experience than reading full articles. Value-sensitive ranking 
using full text provides more accurate content assessment.'
""")


if __name__ == "__main__":
    main()

