"""
Fetch Real Articles from NewsAPI
================================
This script fetches 250 real articles from NewsAPI and saves them locally.
Run this ONCE, then all analysis scripts use the saved data.

Usage:
    1. Create .env file with: NEWSAPI_KEY=your_key_here
    2. Run: python scripts/fetch_real_articles.py
    3. Articles saved to: analysis/real_articles_dataset.json
"""

import os
import json
import requests
import time
from datetime import datetime
from pathlib import Path

# Load API key from .env file
def load_api_key():
    env_path = Path(__file__).parent.parent / '.env'
    if not env_path.exists():
        print("ERROR: .env file not found!")
        print("Please create value-news-feed/.env with:")
        print("NEWSAPI_KEY=your_api_key_here")
        return None
    
    with open(env_path, 'r') as f:
        for line in f:
            if line.startswith('NEWSAPI_KEY='):
                key = line.strip().split('=', 1)[1]
                if key and key != 'paste_your_api_key_here':
                    return key
    
    print("ERROR: Valid API key not found in .env file")
    return None


def fetch_articles(api_key, query, page_size=100):
    """Fetch articles from NewsAPI for a given query."""
    url = "https://newsapi.org/v2/everything"
    params = {
        'q': query,
        'apiKey': api_key,
        'pageSize': page_size,
        'language': 'en',
        'sortBy': 'relevancy'
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        
        if response.status_code == 200 and data.get('status') == 'ok':
            return data.get('articles', [])
        else:
            print(f"  API Error for '{query}': {data.get('message', 'Unknown error')}")
            return []
    except Exception as e:
        print(f"  Request failed for '{query}': {e}")
        return []


def main():
    print("=" * 60)
    print("NewsAPI Article Fetcher")
    print("=" * 60)
    
    # Load API key
    api_key = load_api_key()
    if not api_key:
        return
    
    print(f"API Key loaded: {api_key[:8]}...")
    print()
    
    # Topics to fetch (diverse coverage)
    topics = [
        ("technology", 50),      # Tech news
        ("politics", 40),        # Political news
        ("health", 35),          # Health/medical
        ("climate change", 30),  # Environmental
        ("economy business", 30),# Business/finance
        ("science research", 25),# Scientific
        ("education", 20),       # Educational
        ("sports", 20),          # Sports
    ]
    
    all_articles = []
    seen_titles = set()  # Avoid duplicates
    
    print("Fetching articles...")
    print("-" * 60)
    
    for query, target_count in topics:
        print(f"Fetching '{query}' (target: {target_count})...", end=" ")
        
        articles = fetch_articles(api_key, query, page_size=target_count + 20)
        
        added = 0
        for article in articles:
            # Skip if missing required fields
            if not article.get('title') or not article.get('description'):
                continue
            
            # Skip duplicates
            title = article['title']
            if title in seen_titles:
                continue
            seen_titles.add(title)
            
            # Clean article data
            clean_article = {
                'title': article['title'],
                'description': article['description'] or '',
                'source': article.get('source', {}).get('name', 'Unknown'),
                'url': article.get('url', ''),
                'publishedAt': article.get('publishedAt', ''),
                'topic_query': query  # Track which query found this
            }
            
            all_articles.append(clean_article)
            added += 1
            
            if added >= target_count:
                break
        
        print(f"got {added} articles")
        time.sleep(0.5)  # Be nice to the API
    
    print("-" * 60)
    print(f"Total unique articles: {len(all_articles)}")
    print()
    
    # Save to JSON
    output_dir = Path(__file__).parent.parent / 'analysis'
    output_dir.mkdir(exist_ok=True)
    output_path = output_dir / 'real_articles_dataset.json'
    
    dataset = {
        'metadata': {
            'fetched_at': datetime.now().isoformat(),
            'total_articles': len(all_articles),
            'topics': [t[0] for t in topics],
            'source': 'NewsAPI.org'
        },
        'articles': all_articles
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)
    
    print(f"Saved to: {output_path}")
    print()
    
    # Summary by topic
    print("Articles by topic:")
    topic_counts = {}
    for article in all_articles:
        topic = article['topic_query']
        topic_counts[topic] = topic_counts.get(topic, 0) + 1
    
    for topic, count in sorted(topic_counts.items(), key=lambda x: -x[1]):
        print(f"  {topic}: {count}")
    
    print()
    print("=" * 60)
    print("SUCCESS! You can now run the analysis scripts.")
    print("=" * 60)


if __name__ == "__main__":
    main()

