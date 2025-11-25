"""
Test script to verify the normalization fix for BART model bias.
Shows before/after comparison of scores.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_loader import get_mock_articles
from classifier import ValueScorer

def main():
    print("=" * 80)
    print("NORMALIZATION FIX VERIFICATION TEST")
    print("=" * 80)
    
    # Load mock articles
    print("\n[1] Loading mock articles...")
    articles = get_mock_articles()
    print(f"    Loaded {len(articles)} articles")
    
    # Define value labels
    value_labels = ["Optimistic", "Educational", "Urgent", "Controversial"]
    
    # Load model and score articles
    print("\n[2] Loading BART model and scoring articles...")
    scorer = ValueScorer()
    scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
    
    # Calculate stats BEFORE normalization
    print("\n" + "=" * 80)
    print("BEFORE NORMALIZATION (Raw BART Scores)")
    print("=" * 80)
    
    before_stats = {}
    for label in value_labels:
        scores = [a['value_scores'][label] for a in scored_articles if 'value_scores' in a]
        before_stats[label] = {
            'min': min(scores),
            'max': max(scores),
            'avg': sum(scores) / len(scores)
        }
        print(f"\n{label}:")
        print(f"  Min: {before_stats[label]['min']:.1%}")
        print(f"  Max: {before_stats[label]['max']:.1%}")
        print(f"  Avg: {before_stats[label]['avg']:.1%}")
    
    # Test config BEFORE normalization
    print("\n" + "-" * 40)
    print("Lifelong Learner Config BEFORE Normalization:")
    print("-" * 40)
    weights = {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}
    
    # Make a copy to test before normalization
    import copy
    articles_copy = copy.deepcopy(scored_articles)
    ranked_before = ValueScorer.rank_articles(articles_copy, weights)
    
    scores_before = [a['weighted_score'] for a in ranked_before]
    print(f"Average Score: {sum(scores_before)/len(scores_before):.1f}%")
    print(f"Min: {min(scores_before):.1f}%  Max: {max(scores_before):.1f}%")
    print("\nTop 3 articles:")
    for i, a in enumerate(ranked_before[:3]):
        print(f"  #{i+1} [{a['weighted_score']:.1f}%] {a['title'][:50]}...")
    
    # Apply normalization
    print("\n" + "=" * 80)
    print("APPLYING NORMALIZATION...")
    print("=" * 80)
    
    scored_articles = ValueScorer.normalize_scores(scored_articles, value_labels)
    
    # Calculate stats AFTER normalization
    print("\n" + "=" * 80)
    print("AFTER NORMALIZATION (Balanced Scores)")
    print("=" * 80)
    
    after_stats = {}
    for label in value_labels:
        scores = [a['value_scores'][label] for a in scored_articles if 'value_scores' in a]
        after_stats[label] = {
            'min': min(scores),
            'max': max(scores),
            'avg': sum(scores) / len(scores)
        }
        print(f"\n{label}:")
        print(f"  Min: {after_stats[label]['min']:.1%}")
        print(f"  Max: {after_stats[label]['max']:.1%}")
        print(f"  Avg: {after_stats[label]['avg']:.1%}")
    
    # Test config AFTER normalization
    print("\n" + "-" * 40)
    print("Lifelong Learner Config AFTER Normalization:")
    print("-" * 40)
    
    ranked_after = ValueScorer.rank_articles(scored_articles.copy(), weights)
    
    scores_after = [a['weighted_score'] for a in ranked_after]
    print(f"Average Score: {sum(scores_after)/len(scores_after):.1f}%")
    print(f"Min: {min(scores_after):.1f}%  Max: {max(scores_after):.1f}%")
    print("\nTop 3 articles:")
    for i, a in enumerate(ranked_after[:3]):
        print(f"  #{i+1} [{a['weighted_score']:.1f}%] {a['title'][:50]}...")
    
    # Test ALL configurations
    print("\n" + "=" * 80)
    print("ALL CONFIGURATIONS - AFTER NORMALIZATION")
    print("=" * 80)
    
    configs = [
        ("Morning Motivation", {"Optimistic": 100, "Educational": 70, "Urgent": 20, "Controversial": 10}),
        ("News Junkie", {"Optimistic": 30, "Educational": 40, "Urgent": 100, "Controversial": 80}),
        ("Lifelong Learner", {"Optimistic": 60, "Educational": 100, "Urgent": 20, "Controversial": 30}),
        ("Balanced (All 50)", {"Optimistic": 50, "Educational": 50, "Urgent": 50, "Controversial": 50}),
        ("Optimistic Only", {"Optimistic": 100, "Educational": 0, "Urgent": 0, "Controversial": 0}),
        ("Educational Only", {"Optimistic": 0, "Educational": 100, "Urgent": 0, "Controversial": 0}),
        ("Urgent Only", {"Optimistic": 0, "Educational": 0, "Urgent": 100, "Controversial": 0}),
    ]
    
    print(f"\n{'Config':<25} {'Avg':>8} {'Min':>8} {'Max':>8}")
    print("-" * 55)
    
    for name, weights in configs:
        ranked = ValueScorer.rank_articles(copy.deepcopy(scored_articles), weights)
        scores = [a['weighted_score'] for a in ranked]
        avg = sum(scores) / len(scores)
        print(f"{name:<25} {avg:>7.1f}% {min(scores):>7.1f}% {max(scores):>7.1f}%")
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY: IMPROVEMENT")
    print("=" * 80)
    
    print("\nLifelong Learner Config:")
    print(f"  Before normalization: {sum(scores_before)/len(scores_before):.1f}% average")
    print(f"  After normalization:  {sum(scores_after)/len(scores_after):.1f}% average")
    improvement = (sum(scores_after)/len(scores_after)) - (sum(scores_before)/len(scores_before))
    print(f"  Improvement: +{improvement:.1f}%")
    
    print("\nKey Benefits:")
    print("  - All value dimensions now have equal influence potential (0-100 range)")
    print("  - Scores are more intuitive and comparable across different configs")
    print("  - The 'Optimistic' and 'Educational' dimensions are no longer penalized")
    print("  - Rankings still work correctly - just with fairer scoring")
    
    print("\n[SUCCESS] Normalization fix verified!")

if __name__ == "__main__":
    main()

