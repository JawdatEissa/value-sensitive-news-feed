"""
Value Scoring Engine for Value-Sensitive News Feed
Uses Zero-Shot Classification to score articles against user-defined values.
"""

import streamlit as st
from transformers import pipeline
from typing import List, Dict
import warnings

# Suppress warnings from transformers
warnings.filterwarnings('ignore')


class ValueScorer:
    """
    Zero-Shot Classification engine for scoring news articles against value dimensions.
    
    Key Design Decision (Data-Centric AI):
    - Articles are scored ONCE when fetched
    - Slider changes only trigger fast math (weighted sum), NOT model re-inference
    - This ensures real-time responsiveness (<100ms per slider change)
    """
    
    def __init__(self, model_name: str = "facebook/bart-large-mnli"):
        """
        Initialize the Value Scorer with a zero-shot classification model.
        
        Args:
            model_name: HuggingFace model identifier (default: BART-large-MNLI)
        
        Note: This model is cached by Streamlit to avoid reloading on every interaction.
        """
        print(f"[INFO] Loading model: {model_name}")
        print("[INFO] This may take 30-60 seconds on first run...")
        
        try:
            # Load zero-shot classification pipeline
            # Device=-1 forces CPU (works everywhere, no GPU needed)
            self.pipeline = pipeline(
                "zero-shot-classification",
                model=model_name,
                device=-1  # CPU mode for compatibility
            )
            print("[SUCCESS] Model loaded successfully!")
            
        except Exception as e:
            print(f"[ERROR] Failed to load model: {str(e)}")
            raise
    
    def score_articles(
        self, 
        articles: List[Dict], 
        value_labels: List[str],
        verbose: bool = False
    ) -> List[Dict]:
        """
        Score articles ONCE against value dimensions.
        Stores scores directly in article dictionaries.
        
        Args:
            articles: List of article dictionaries from data_loader
            value_labels: List of value dimension strings (e.g., ['Optimistic', 'Educational'])
            verbose: Print progress for each article
        
        Returns:
            Same articles list, now with 'value_scores' field added to each article
            
        Example:
            article['value_scores'] = {
                'Optimistic': 0.85,
                'Educational': 0.62,
                'Urgent': 0.23,
                ...
            }
        """
        if not articles:
            print("[WARNING] No articles to score")
            return articles
        
        if not value_labels:
            print("[WARNING] No value labels provided")
            return articles
        
        print(f"[INFO] Scoring {len(articles)} articles against {len(value_labels)} values...")
        print(f"[INFO] Values: {', '.join(value_labels)}")
        
        for idx, article in enumerate(articles):
            try:
                # Combine title and description for richer context
                title = article.get('title', '')
                description = article.get('description', '')
                text = f"{title}. {description}".strip()
                
                if not text or text == ".":
                    text = title or description or "No content"
                
                if verbose:
                    print(f"\n[{idx+1}/{len(articles)}] Scoring: {title[:60]}...")
                
                # Run zero-shot classification
                # This is the EXPENSIVE operation - we only do it ONCE per article
                result = self.pipeline(
                    text,
                    candidate_labels=value_labels,
                    multi_label=True  # Allow multiple values to be true simultaneously
                )
                
                # Convert result to clean dictionary
                # Map each label to its probability score
                scores_dict = {}
                for label, score in zip(result['labels'], result['scores']):
                    scores_dict[label] = float(score)
                
                # Store scores in article dictionary
                article['value_scores'] = scores_dict
                
                if verbose:
                    print(f"    Scores: {scores_dict}")
            
            except Exception as e:
                print(f"[ERROR] Failed to score article: {title[:60]}...")
                print(f"    Error: {str(e)}")
                # Assign neutral scores on failure
                article['value_scores'] = {label: 0.5 for label in value_labels}
        
        print(f"[SUCCESS] Scored all articles!")
        return articles
    
    @staticmethod
    def normalize_scores(articles: List[Dict], value_labels: List[str]) -> List[Dict]:
        """
        Normalize scores per dimension using min-max scaling.
        
        This fixes the BART model bias where some dimensions (Urgent, Controversial)
        consistently score higher than others (Optimistic, Educational).
        
        After normalization:
        - Each dimension's scores range from 0 to 100
        - The highest-scoring article per dimension gets 100
        - The lowest-scoring article per dimension gets 0
        - Other articles are proportionally scaled
        
        This ensures all value dimensions have EQUAL INFLUENCE POTENTIAL.
        """
        if not articles or not value_labels:
            return articles
        
        # Calculate min/max for each dimension
        stats = {}
        for label in value_labels:
            scores = [
                a.get('value_scores', {}).get(label, 0) 
                for a in articles 
                if 'value_scores' in a
            ]
            if scores:
                stats[label] = {
                    'min': min(scores),
                    'max': max(scores),
                    'range': max(scores) - min(scores)
                }
        
        # Normalize each article's scores
        for article in articles:
            if 'value_scores' not in article:
                continue
            
            normalized = {}
            for label, score in article['value_scores'].items():
                if label in stats and stats[label]['range'] > 0:
                    # Min-max normalization to 0-1 range
                    normalized[label] = (score - stats[label]['min']) / stats[label]['range']
                else:
                    # No range means all articles have same score, use original
                    normalized[label] = score
            
            # Store both original and normalized scores
            article['value_scores_raw'] = article['value_scores'].copy()
            article['value_scores'] = normalized
        
        print(f"[INFO] Normalized scores across {len(value_labels)} dimensions")
        return articles
    
    @staticmethod
    def calculate_weighted_score(
        article: Dict, 
        slider_weights: Dict[str, float]
    ) -> float:
        """
        Calculate final weighted score based on user slider values.
        
        THIS IS THE FAST FUNCTION - Pure math, NO model inference.
        Called every time user moves a slider.
        
        Args:
            article: Article dict with 'value_scores' field
            slider_weights: Dict mapping value labels to user weights (0-100)
            
        Returns:
            Weighted score (0-100 scale for display)
            
        Formula:
            FinalScore = Σ(P(value_i | article) × w_i)
            where w_i = slider_value_i / 100
            
        Example:
            article['value_scores'] = {'Optimistic': 0.8, 'Urgent': 0.2}
            slider_weights = {'Optimistic': 100, 'Urgent': 0}
            → score = (0.8 * 1.0) + (0.2 * 0.0) = 0.8 → 80/100
        """
        if 'value_scores' not in article:
            return 0.0
        
        value_scores = article['value_scores']
        total_score = 0.0
        total_weight = 0.0
        
        # Weighted average of value scores
        for label, model_score in value_scores.items():
            user_weight = slider_weights.get(label, 50) / 100.0  # Normalize to 0-1
            total_score += model_score * user_weight
            total_weight += user_weight
        
        # Avoid division by zero
        if total_weight == 0:
            return 0.0
        
        # Return as 0-100 scale for display
        final_score = (total_score / total_weight) * 100
        return round(final_score, 2)
    
    @staticmethod
    def rank_articles(
        articles: List[Dict],
        slider_weights: Dict[str, float]
    ) -> List[Dict]:
        """
        Rank articles by weighted score (highest first).
        
        Args:
            articles: List of scored articles
            slider_weights: Current user slider values
            
        Returns:
            Articles sorted by weighted score (descending)
        """
        # Calculate weighted score for each article
        for article in articles:
            article['weighted_score'] = ValueScorer.calculate_weighted_score(
                article, slider_weights
            )
        
        # Sort by weighted score (highest first)
        ranked = sorted(
            articles,
            key=lambda x: x.get('weighted_score', 0),
            reverse=True
        )
        
        return ranked


# Streamlit cached model loader
@st.cache_resource
def load_value_scorer(model_name: str = "facebook/bart-large-mnli") -> ValueScorer:
    """
    Load and cache the ValueScorer model.
    Streamlit will only call this ONCE per session, even if user interacts multiple times.
    
    Args:
        model_name: HuggingFace model identifier
        
    Returns:
        Cached ValueScorer instance
    """
    return ValueScorer(model_name=model_name)


# Test function
if __name__ == "__main__":
    print("=" * 60)
    print("Testing Value Scoring Engine")
    print("=" * 60)
    
    # Sample articles for testing
    test_articles = [
        {
            "title": "Breakthrough in Renewable Energy: Solar Panels Now 50% More Efficient",
            "description": "Scientists announce major advancement that could accelerate clean energy adoption worldwide.",
            "source": "Tech News",
            "url": "#",
            "urlToImage": "#",
            "publishedAt": "2024-01-01"
        },
        {
            "title": "Breaking: Major Earthquake Strikes Region, Thousands Affected",
            "description": "Emergency services scramble to respond as disaster unfolds. Urgent aid needed.",
            "source": "Global News",
            "url": "#",
            "urlToImage": "#",
            "publishedAt": "2024-01-01"
        },
        {
            "title": "Understanding Machine Learning: A Comprehensive Guide for Beginners",
            "description": "Educational deep-dive into AI fundamentals with clear explanations and examples.",
            "source": "Learning Hub",
            "url": "#",
            "urlToImage": "#",
            "publishedAt": "2024-01-01"
        },
    ]
    
    # Value dimensions to test
    test_values = ["Optimistic", "Educational", "Urgent"]
    
    print("\n[TEST 1] Loading model...")
    print("-" * 60)
    try:
        scorer = ValueScorer()
        print("[SUCCESS] Model loaded\n")
    except Exception as e:
        print(f"[ERROR] Model loading failed: {e}")
        print("[INFO] This test requires internet connection and ~2GB disk space")
        exit(1)
    
    print("\n[TEST 2] Scoring articles...")
    print("-" * 60)
    scored_articles = scorer.score_articles(test_articles, test_values, verbose=True)
    
    print("\n\n[TEST 3] Calculating weighted scores...")
    print("-" * 60)
    
    # Scenario A: User wants optimistic news
    print("\nScenario A: User prioritizes 'Optimistic' (100)")
    slider_weights_a = {"Optimistic": 100, "Educational": 0, "Urgent": 0}
    ranked_a = ValueScorer.rank_articles(scored_articles.copy(), slider_weights_a)
    
    for idx, article in enumerate(ranked_a):
        print(f"  #{idx+1} (Score: {article['weighted_score']:.1f}): {article['title'][:60]}")
    
    # Scenario B: User wants urgent news
    print("\nScenario B: User prioritizes 'Urgent' (100)")
    slider_weights_b = {"Optimistic": 0, "Educational": 0, "Urgent": 100}
    ranked_b = ValueScorer.rank_articles(scored_articles.copy(), slider_weights_b)
    
    for idx, article in enumerate(ranked_b):
        print(f"  #{idx+1} (Score: {article['weighted_score']:.1f}): {article['title'][:60]}")
    
    print("\n" + "=" * 60)
    print("[SUCCESS] Value Scoring Engine tests complete!")
    print("=" * 60)
    print("\n[KEY INSIGHT] Notice how the same articles rank differently")
    print("based on user values - this is DATA-CENTRIC AI in action!")

