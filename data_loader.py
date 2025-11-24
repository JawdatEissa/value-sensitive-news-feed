"""
Data Loader Module for Value-Sensitive News Feed
Fetches news articles from NewsAPI with mock data fallback.
"""

import requests
from typing import List, Dict, Optional
from datetime import datetime, timedelta


def get_mock_articles() -> List[Dict]:
    """
    Returns hardcoded mock articles for testing without API key.
    Covers diverse value dimensions: optimistic, urgent, educational, controversial.
    """
    mock_articles = [
        {
            "title": "Breakthrough in Solar Technology Could Power Cities at Night",
            "description": "Scientists develop revolutionary energy storage system that captures solar energy during the day and releases it efficiently after sunset, potentially transforming renewable energy infrastructure.",
            "source": "Science Daily",
            "url": "https://example.com/solar-breakthrough",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Solar+Tech",
            "publishedAt": (datetime.now() - timedelta(hours=2)).isoformat(),
        },
        {
            "title": "Climate Scientists Warn: Tipping Point Reached in Arctic Ice Melt",
            "description": "Urgent new research indicates irreversible climate feedback loops have begun. Experts call for immediate global action to prevent catastrophic consequences within the next decade.",
            "source": "Global Climate Watch",
            "url": "https://example.com/climate-warning",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Climate+Warning",
            "publishedAt": (datetime.now() - timedelta(hours=5)).isoformat(),
        },
        {
            "title": "New Study Explains Why Misinformation Spreads Faster Than Facts",
            "description": "Comprehensive research from MIT reveals the psychological and algorithmic mechanisms behind viral misinformation. Study provides evidence-based strategies for improving media literacy.",
            "source": "MIT Technology Review",
            "url": "https://example.com/misinformation-study",
            "urlToImage": "https://via.placeholder.com/400x200/2196F3/ffffff?text=Research",
            "publishedAt": (datetime.now() - timedelta(hours=8)).isoformat(),
        },
        {
            "title": "You Won't Believe What This Celebrity Did! (SHOCKING)",
            "description": "Click to see the unbelievable photos that everyone is talking about! This will blow your mind!",
            "source": "Viral Buzz",
            "url": "https://example.com/clickbait",
            "urlToImage": "https://via.placeholder.com/400x200/FF9800/ffffff?text=Clickbait",
            "publishedAt": (datetime.now() - timedelta(hours=12)).isoformat(),
        },
        {
            "title": "Local Community Rallies to Build Free Coding School for Underprivileged Youth",
            "description": "Grassroots initiative in downtown area establishes tech education center, offering free programming courses and mentorship to low-income students. Program already showing promising results.",
            "source": "Local News Network",
            "url": "https://example.com/community-coding",
            "urlToImage": "https://via.placeholder.com/400x200/9C27B0/ffffff?text=Community",
            "publishedAt": (datetime.now() - timedelta(hours=15)).isoformat(),
        },
        {
            "title": "Political Division Deepens as Both Parties Refuse Compromise on Key Issues",
            "description": "Partisan gridlock continues with both sides accusing each other of obstruction. Analysts predict increasing polarization could threaten democratic institutions.",
            "source": "Political Observer",
            "url": "https://example.com/political-division",
            "urlToImage": "https://via.placeholder.com/400x200/607D8B/ffffff?text=Politics",
            "publishedAt": (datetime.now() - timedelta(hours=18)).isoformat(),
        },
        {
            "title": "Understanding Quantum Computing: A Beginner's Guide to the Future",
            "description": "Comprehensive explainer breaks down complex quantum mechanics concepts into accessible language. Learn how quantum computers work and why they matter for the future of technology.",
            "source": "Tech Educator",
            "url": "https://example.com/quantum-guide",
            "urlToImage": "https://via.placeholder.com/400x200/00BCD4/ffffff?text=Education",
            "publishedAt": (datetime.now() - timedelta(hours=24)).isoformat(),
        },
        {
            "title": "Economic Recovery Exceeds Expectations as Job Growth Surges",
            "description": "Latest employment data shows robust job creation across multiple sectors. Economists optimistic about sustained growth and wage increases for workers.",
            "source": "Economic Times",
            "url": "https://example.com/job-growth",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Economy",
            "publishedAt": (datetime.now() - timedelta(hours=30)).isoformat(),
        },
        {
            "title": "Pandemic Preparedness Gaps Revealed in New Government Report",
            "description": "Critical analysis finds major vulnerabilities in public health infrastructure. Report warns that lessons from recent pandemic may not prevent future crises without significant reforms.",
            "source": "Health Policy Journal",
            "url": "https://example.com/pandemic-gaps",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Health+Alert",
            "publishedAt": (datetime.now() - timedelta(hours=36)).isoformat(),
        },
        {
            "title": "Student Invents Device to Clean Ocean Plastic Using Wave Energy",
            "description": "Innovative young engineer designs self-powered ocean cleanup system. Prototype successfully removes microplastics while generating renewable energy from wave motion.",
            "source": "Innovation Weekly",
            "url": "https://example.com/ocean-cleanup",
            "urlToImage": "https://via.placeholder.com/400x200/03A9F4/ffffff?text=Innovation",
            "publishedAt": (datetime.now() - timedelta(hours=40)).isoformat(),
        },
    ]
    
    return mock_articles


def fetch_news(topic: str, api_key: Optional[str] = None, max_articles: int = 10) -> Dict:
    """
    Fetch news articles from NewsAPI or return mock data if no API key provided.
    
    Args:
        topic: Search query topic (e.g., "Climate Change", "Technology")
        api_key: NewsAPI key (if None or empty, uses mock data)
        max_articles: Maximum number of articles to fetch (default 10 for speed)
        
    Returns:
        Dictionary with 'status', 'articles', and optional 'message' keys
        - status: 'success' or 'error'
        - articles: List of article dictionaries
        - message: Error message (if status is 'error')
    """
    
    # Use mock data if no API key provided
    if not api_key or api_key.strip() == "" or api_key == "your_api_key_here":
        print("[INFO] Using mock data (no API key provided)")
        return {
            "status": "success",
            "articles": get_mock_articles()[:max_articles],
            "message": "Using mock data - add API key for real news"
        }
    
    # NewsAPI endpoint
    url = "https://newsapi.org/v2/everything"
    
    # Request parameters
    params = {
        "q": topic,
        "apiKey": api_key,
        "language": "en",
        "sortBy": "publishedAt",
        "pageSize": max_articles,
    }
    
    try:
        # Make API request
        response = requests.get(url, params=params, timeout=10)
        
        # Handle rate limiting (429)
        if response.status_code == 429:
            return {
                "status": "error",
                "articles": [],
                "message": "[WARNING] API rate limit exceeded. Using mock data instead.",
                "fallback_articles": get_mock_articles()[:max_articles]
            }
        
        # Handle unauthorized (401)
        if response.status_code == 401:
            return {
                "status": "error",
                "articles": [],
                "message": "[ERROR] Invalid API key. Please check your NewsAPI key.",
                "fallback_articles": get_mock_articles()[:max_articles]
            }
        
        # Handle other HTTP errors
        if response.status_code != 200:
            return {
                "status": "error",
                "articles": [],
                "message": f"[WARNING] API error (status {response.status_code}). Using mock data.",
                "fallback_articles": get_mock_articles()[:max_articles]
            }
        
        # Parse JSON response
        data = response.json()
        
        if data.get("status") != "ok":
            return {
                "status": "error",
                "articles": [],
                "message": f"[WARNING] API returned error: {data.get('message', 'Unknown error')}",
                "fallback_articles": get_mock_articles()[:max_articles]
            }
        
        # Extract and clean articles
        raw_articles = data.get("articles", [])
        
        if not raw_articles:
            return {
                "status": "error",
                "articles": [],
                "message": f"[WARNING] No articles found for topic: '{topic}'. Try a different search term.",
                "fallback_articles": get_mock_articles()[:max_articles]
            }
        
        # Clean and structure articles
        cleaned_articles = []
        for article in raw_articles:
            # Skip articles with missing critical fields
            if not article.get("title") or article.get("title") == "[Removed]":
                continue
            
            # Handle source - can be dict or string
            source = article.get("source", {})
            if isinstance(source, dict):
                source_name = source.get("name", "Unknown Source")
            else:
                source_name = str(source)
            
            cleaned_article = {
                "title": article.get("title", "No Title"),
                "description": article.get("description", "No description available."),
                "source": source_name,
                "url": article.get("url", "#"),
                "urlToImage": article.get("urlToImage") or "https://via.placeholder.com/400x200/607D8B/ffffff?text=No+Image",
                "publishedAt": article.get("publishedAt", datetime.now().isoformat()),
            }
            cleaned_articles.append(cleaned_article)
        
        return {
            "status": "success",
            "articles": cleaned_articles,
            "message": f"[SUCCESS] Fetched {len(cleaned_articles)} articles about '{topic}'"
        }
    
    except requests.exceptions.Timeout:
        return {
            "status": "error",
            "articles": [],
            "message": "[WARNING] Request timed out. Check your internet connection.",
            "fallback_articles": get_mock_articles()[:max_articles]
        }
    
    except requests.exceptions.ConnectionError:
        return {
            "status": "error",
            "articles": [],
            "message": "[WARNING] Connection error. Check your internet connection.",
            "fallback_articles": get_mock_articles()[:max_articles]
        }
    
    except requests.exceptions.RequestException as e:
        return {
            "status": "error",
            "articles": [],
            "message": f"[WARNING] Network error: {str(e)}",
            "fallback_articles": get_mock_articles()[:max_articles]
        }
    
    except Exception as e:
        return {
            "status": "error",
            "articles": [],
            "message": f"[WARNING] Unexpected error: {str(e)}",
            "fallback_articles": get_mock_articles()[:max_articles]
        }


# Test function
if __name__ == "__main__":
    print("=" * 60)
    print("Testing Data Loader Module")
    print("=" * 60)
    
    # Test 1: Mock mode (no API key)
    print("\n[TEST 1] Mock Data Mode")
    print("-" * 60)
    result = fetch_news("Technology", api_key=None, max_articles=5)
    print(f"Status: {result['status']}")
    print(f"Message: {result['message']}")
    print(f"Articles fetched: {len(result['articles'])}")
    if result['articles']:
        print(f"\nFirst article:")
        print(f"  Title: {result['articles'][0]['title']}")
        print(f"  Source: {result['articles'][0]['source']}")
        print(f"  Description: {result['articles'][0]['description'][:100]}...")
    
    # Test 2: With API key (if you want to test with real API)
    print("\n\n[TEST 2] Real API Mode (Enter your key or press Enter to skip)")
    print("-" * 60)
    test_api_key = input("Enter NewsAPI key (or press Enter to skip): ").strip()
    
    if test_api_key:
        result = fetch_news("Artificial Intelligence", api_key=test_api_key, max_articles=3)
        print(f"Status: {result['status']}")
        print(f"Message: {result['message']}")
        print(f"Articles fetched: {len(result.get('articles', []))}")
        
        if result.get('articles'):
            print(f"\nFirst real article:")
            print(f"  Title: {result['articles'][0]['title']}")
            print(f"  Source: {result['articles'][0]['source']}")
    else:
        print("[SKIPPED] Real API test")
    
    print("\n" + "=" * 60)
    print("[SUCCESS] Data Loader tests complete!")
    print("=" * 60)

