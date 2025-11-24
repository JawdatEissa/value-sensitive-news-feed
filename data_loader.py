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
    Expanded dataset with 35 articles covering diverse value dimensions:
    - Optimistic: Solutions, innovations, success stories
    - Urgent: Crises, warnings, breaking news
    - Educational: Guides, explainers, research
    - Controversial: Polarizing topics, debates
    - Clickbait: Sensational headlines
    """
    mock_articles = [
        # OPTIMISTIC ARTICLES (Solutions & Innovations)
        {
            "title": "Breakthrough in Solar Technology Could Power Cities at Night",
            "description": "Scientists develop revolutionary energy storage system that captures solar energy during the day and releases it efficiently after sunset, potentially transforming renewable energy infrastructure.",
            "source": "Science Daily",
            "url": "https://example.com/solar-breakthrough",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Solar+Tech",
            "publishedAt": (datetime.now() - timedelta(hours=2)).isoformat(),
        },
        {
            "title": "Student Invents Device to Clean Ocean Plastic Using Wave Energy",
            "description": "Innovative young engineer designs self-powered ocean cleanup system. Prototype successfully removes microplastics while generating renewable energy from wave motion.",
            "source": "Innovation Weekly",
            "url": "https://example.com/ocean-cleanup",
            "urlToImage": "https://via.placeholder.com/400x200/03A9F4/ffffff?text=Innovation",
            "publishedAt": (datetime.now() - timedelta(hours=4)).isoformat(),
        },
        {
            "title": "Economic Recovery Exceeds Expectations as Job Growth Surges",
            "description": "Latest employment data shows robust job creation across multiple sectors. Economists optimistic about sustained growth and wage increases for workers.",
            "source": "Economic Times",
            "url": "https://example.com/job-growth",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Economy",
            "publishedAt": (datetime.now() - timedelta(hours=6)).isoformat(),
        },
        {
            "title": "Local Community Rallies to Build Free Coding School for Underprivileged Youth",
            "description": "Grassroots initiative in downtown area establishes tech education center, offering free programming courses and mentorship to low-income students. Program already showing promising results.",
            "source": "Local News Network",
            "url": "https://example.com/community-coding",
            "urlToImage": "https://via.placeholder.com/400x200/9C27B0/ffffff?text=Community",
            "publishedAt": (datetime.now() - timedelta(hours=8)).isoformat(),
        },
        {
            "title": "Medical Breakthrough: New Treatment Cures 90% of Previously Untreatable Disease",
            "description": "Pioneering gene therapy shows remarkable success in clinical trials. Patients who had no hope are now living normal lives thanks to innovative research.",
            "source": "Medical Journal",
            "url": "https://example.com/medical-breakthrough",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Medical+Hope",
            "publishedAt": (datetime.now() - timedelta(hours=10)).isoformat(),
        },
        {
            "title": "Global Collaboration Leads to Historic Environmental Protection Agreement",
            "description": "Nations unite to protect biodiversity hotspots. Largest conservation effort in history promises to safeguard endangered ecosystems for future generations.",
            "source": "Environmental News",
            "url": "https://example.com/conservation-win",
            "urlToImage": "https://via.placeholder.com/400x200/8BC34A/ffffff?text=Conservation",
            "publishedAt": (datetime.now() - timedelta(hours=12)).isoformat(),
        },
        {
            "title": "Tech Companies Pledge Billions to Digital Literacy Programs in Developing Nations",
            "description": "Major technology firms commit resources to bridge digital divide. Initiative aims to provide internet access and computer education to millions of underserved communities.",
            "source": "Tech For Good",
            "url": "https://example.com/digital-literacy",
            "urlToImage": "https://via.placeholder.com/400x200/00BCD4/ffffff?text=Tech+Aid",
            "publishedAt": (datetime.now() - timedelta(hours=14)).isoformat(),
        },
        
        # URGENT ARTICLES (Crises & Warnings)
        {
            "title": "Climate Scientists Warn: Tipping Point Reached in Arctic Ice Melt",
            "description": "Urgent new research indicates irreversible climate feedback loops have begun. Experts call for immediate global action to prevent catastrophic consequences within the next decade.",
            "source": "Global Climate Watch",
            "url": "https://example.com/climate-warning",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Climate+Warning",
            "publishedAt": (datetime.now() - timedelta(hours=1)).isoformat(),
        },
        {
            "title": "Pandemic Preparedness Gaps Revealed in New Government Report",
            "description": "Critical analysis finds major vulnerabilities in public health infrastructure. Report warns that lessons from recent pandemic may not prevent future crises without significant reforms.",
            "source": "Health Policy Journal",
            "url": "https://example.com/pandemic-gaps",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Health+Alert",
            "publishedAt": (datetime.now() - timedelta(hours=3)).isoformat(),
        },
        {
            "title": "BREAKING: Major Earthquake Strikes Metropolitan Area, Thousands Evacuated",
            "description": "Emergency services respond to 7.2 magnitude earthquake. Authorities urge residents to seek shelter immediately as aftershocks continue.",
            "source": "Emergency Alert Network",
            "url": "https://example.com/earthquake-alert",
            "urlToImage": "https://via.placeholder.com/400x200/FF5722/ffffff?text=BREAKING",
            "publishedAt": (datetime.now() - timedelta(minutes=30)).isoformat(),
        },
        {
            "title": "Cybersecurity Experts Warn of Imminent Threat to Critical Infrastructure",
            "description": "New sophisticated malware detected targeting power grids and water systems. Government agencies issue urgent advisory for immediate security updates.",
            "source": "Cybersecurity Today",
            "url": "https://example.com/cyber-threat",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Cyber+Alert",
            "publishedAt": (datetime.now() - timedelta(hours=5)).isoformat(),
        },
        {
            "title": "Food Shortage Crisis Looms as Supply Chain Disruptions Continue",
            "description": "Agricultural experts sound alarm over potential food security issues. Urgent calls for policy intervention as prices surge and availability decreases.",
            "source": "Global Food Watch",
            "url": "https://example.com/food-crisis",
            "urlToImage": "https://via.placeholder.com/400x200/FF6F00/ffffff?text=Food+Alert",
            "publishedAt": (datetime.now() - timedelta(hours=7)).isoformat(),
        },
        {
            "title": "Emergency Climate Summit Called as Heat Records Shatter Worldwide",
            "description": "Unprecedented heatwaves force emergency response. World leaders to convene for emergency climate discussions as extreme weather events multiply.",
            "source": "Weather Emergency Network",
            "url": "https://example.com/heat-emergency",
            "urlToImage": "https://via.placeholder.com/400x200/F44336/ffffff?text=Heat+Alert",
            "publishedAt": (datetime.now() - timedelta(hours=9)).isoformat(),
        },
        
        # EDUCATIONAL ARTICLES (Guides & Explainers)
        {
            "title": "Understanding Quantum Computing: A Beginner's Guide to the Future",
            "description": "Comprehensive explainer breaks down complex quantum mechanics concepts into accessible language. Learn how quantum computers work and why they matter for the future of technology.",
            "source": "Tech Educator",
            "url": "https://example.com/quantum-guide",
            "urlToImage": "https://via.placeholder.com/400x200/00BCD4/ffffff?text=Education",
            "publishedAt": (datetime.now() - timedelta(hours=11)).isoformat(),
        },
        {
            "title": "New Study Explains Why Misinformation Spreads Faster Than Facts",
            "description": "Comprehensive research from MIT reveals the psychological and algorithmic mechanisms behind viral misinformation. Study provides evidence-based strategies for improving media literacy.",
            "source": "MIT Technology Review",
            "url": "https://example.com/misinformation-study",
            "urlToImage": "https://via.placeholder.com/400x200/2196F3/ffffff?text=Research",
            "publishedAt": (datetime.now() - timedelta(hours=13)).isoformat(),
        },
        {
            "title": "How Machine Learning Actually Works: Demystifying AI for Everyone",
            "description": "Clear, jargon-free explanation of artificial intelligence and machine learning. Understand the fundamentals without needing a computer science degree.",
            "source": "AI Explained",
            "url": "https://example.com/ml-explained",
            "urlToImage": "https://via.placeholder.com/400x200/3F51B5/ffffff?text=AI+Guide",
            "publishedAt": (datetime.now() - timedelta(hours=15)).isoformat(),
        },
        {
            "title": "The Science Behind Vaccines: A Complete Evidence-Based Overview",
            "description": "Medical experts provide comprehensive guide to vaccine development, testing, and efficacy. Peer-reviewed research explains immunology in accessible terms.",
            "source": "Science Communicator",
            "url": "https://example.com/vaccine-science",
            "urlToImage": "https://via.placeholder.com/400x200/009688/ffffff?text=Medical+Ed",
            "publishedAt": (datetime.now() - timedelta(hours=17)).isoformat(),
        },
        {
            "title": "Understanding Blockchain Technology: Beyond the Cryptocurrency Hype",
            "description": "Technical but accessible deep-dive into distributed ledger technology. Learn about real-world applications, limitations, and future potential.",
            "source": "Tech Deep Dive",
            "url": "https://example.com/blockchain-guide",
            "urlToImage": "https://via.placeholder.com/400x200/00BCD4/ffffff?text=Blockchain",
            "publishedAt": (datetime.now() - timedelta(hours=19)).isoformat(),
        },
        {
            "title": "Climate Change Explained: What the IPCC Report Really Means for Our Future",
            "description": "Scientists break down latest climate assessment into understandable insights. Comprehensive guide to understanding projections, risks, and mitigation strategies.",
            "source": "Climate Education Network",
            "url": "https://example.com/climate-explained",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=Climate+Ed",
            "publishedAt": (datetime.now() - timedelta(hours=21)).isoformat(),
        },
        
        # CONTROVERSIAL ARTICLES (Polarizing Topics)
        {
            "title": "Political Division Deepens as Both Parties Refuse Compromise on Key Issues",
            "description": "Partisan gridlock continues with both sides accusing each other of obstruction. Analysts predict increasing polarization could threaten democratic institutions.",
            "source": "Political Observer",
            "url": "https://example.com/political-division",
            "urlToImage": "https://via.placeholder.com/400x200/607D8B/ffffff?text=Politics",
            "publishedAt": (datetime.now() - timedelta(hours=16)).isoformat(),
        },
        {
            "title": "Debate Rages Over AI Regulation as Tech Giants Fight New Legislation",
            "description": "Proposed AI safety laws spark fierce opposition from industry. Lawmakers and tech companies clash over innovation versus oversight.",
            "source": "Tech Policy Watch",
            "url": "https://example.com/ai-regulation",
            "urlToImage": "https://via.placeholder.com/400x200/FF5722/ffffff?text=AI+Debate",
            "publishedAt": (datetime.now() - timedelta(hours=18)).isoformat(),
        },
        {
            "title": "Immigration Reform Proposals Spark Heated National Debate",
            "description": "New legislation divides public opinion sharply. Protests and counter-protests erupt as communities take opposing stances on border policy.",
            "source": "National Affairs",
            "url": "https://example.com/immigration-debate",
            "urlToImage": "https://via.placeholder.com/400x200/795548/ffffff?text=Debate",
            "publishedAt": (datetime.now() - timedelta(hours=20)).isoformat(),
        },
        {
            "title": "Social Media Giants Accused of Censorship in Political Content Controversy",
            "description": "Platforms face criticism from both sides of political spectrum over content moderation policies. Free speech versus misinformation debate intensifies.",
            "source": "Digital Rights Monitor",
            "url": "https://example.com/censorship-debate",
            "urlToImage": "https://via.placeholder.com/400x200/9E9E9E/ffffff?text=Controversy",
            "publishedAt": (datetime.now() - timedelta(hours=22)).isoformat(),
        },
        {
            "title": "Education System Overhaul Proposal Divides Parents and Teachers",
            "description": "Controversial new curriculum standards spark backlash. Communities split over competing visions for future of public education.",
            "source": "Education Weekly",
            "url": "https://example.com/education-debate",
            "urlToImage": "https://via.placeholder.com/400x200/607D8B/ffffff?text=Ed+Debate",
            "publishedAt": (datetime.now() - timedelta(hours=24)).isoformat(),
        },
        
        # CLICKBAIT ARTICLES (Sensational Headlines)
        {
            "title": "You Won't Believe What This Celebrity Did! (SHOCKING)",
            "description": "Click to see the unbelievable photos that everyone is talking about! This will blow your mind!",
            "source": "Viral Buzz",
            "url": "https://example.com/clickbait",
            "urlToImage": "https://via.placeholder.com/400x200/FF9800/ffffff?text=Clickbait",
            "publishedAt": (datetime.now() - timedelta(hours=26)).isoformat(),
        },
        {
            "title": "This One Weird Trick Will Change Your Life Forever!",
            "description": "Doctors hate this! Number 7 will SHOCK you! Click now before this secret is banned!",
            "source": "Clickbait Central",
            "url": "https://example.com/weird-trick",
            "urlToImage": "https://via.placeholder.com/400x200/FF9800/ffffff?text=Weird+Trick",
            "publishedAt": (datetime.now() - timedelta(hours=28)).isoformat(),
        },
        {
            "title": "10 Things About [Topic] That Will Blow Your Mind! Number 3 is INSANE!",
            "description": "You won't believe what we discovered! These shocking facts will change everything you thought you knew!",
            "source": "Viral Content Farm",
            "url": "https://example.com/listicle-bait",
            "urlToImage": "https://via.placeholder.com/400x200/FFC107/ffffff?text=Top+10",
            "publishedAt": (datetime.now() - timedelta(hours=30)).isoformat(),
        },
        {
            "title": "BREAKING: Is This the End? What Experts Don't Want You to Know!",
            "description": "Shocking revelation will change everything! Click to discover the truth they've been hiding!",
            "source": "Sensational News",
            "url": "https://example.com/conspiracy-bait",
            "urlToImage": "https://via.placeholder.com/400x200/FF5722/ffffff?text=SHOCKING",
            "publishedAt": (datetime.now() - timedelta(hours=32)).isoformat(),
        },
        
        # BALANCED/NEUTRAL ARTICLES (Mix of values)
        {
            "title": "Remote Work Study Shows Mixed Results for Productivity and Well-Being",
            "description": "Comprehensive analysis reveals both benefits and challenges of distributed work. Research suggests flexible hybrid models may be optimal solution.",
            "source": "Workplace Research Institute",
            "url": "https://example.com/remote-work",
            "urlToImage": "https://via.placeholder.com/400x200/9C27B0/ffffff?text=Work+Study",
            "publishedAt": (datetime.now() - timedelta(hours=34)).isoformat(),
        },
        {
            "title": "New Study on Social Media Impact Reveals Complex Effects on Mental Health",
            "description": "Research finds nuanced relationship between platform use and psychological well-being. Age, usage patterns, and content type all play significant roles.",
            "source": "Psychology Today",
            "url": "https://example.com/social-media-study",
            "urlToImage": "https://via.placeholder.com/400x200/E91E63/ffffff?text=Mental+Health",
            "publishedAt": (datetime.now() - timedelta(hours=36)).isoformat(),
        },
        {
            "title": "Electric Vehicle Adoption Grows Steadily Despite Infrastructure Challenges",
            "description": "EV sales continue upward trend while charging network expansion lags. Industry experts discuss both progress and remaining obstacles.",
            "source": "Auto Industry News",
            "url": "https://example.com/ev-adoption",
            "urlToImage": "https://via.placeholder.com/400x200/4CAF50/ffffff?text=EV+News",
            "publishedAt": (datetime.now() - timedelta(hours=38)).isoformat(),
        },
        {
            "title": "Urban Farming Initiatives Show Promise for Local Food Security",
            "description": "Cities experiment with rooftop gardens and vertical farms. Early results demonstrate potential benefits for sustainability and community resilience.",
            "source": "Urban Development Journal",
            "url": "https://example.com/urban-farming",
            "urlToImage": "https://via.placeholder.com/400x200/8BC34A/ffffff?text=Urban+Farm",
            "publishedAt": (datetime.now() - timedelta(hours=40)).isoformat(),
        },
        {
            "title": "Artificial Intelligence in Healthcare: Opportunities and Ethical Concerns",
            "description": "Medical AI tools demonstrate impressive diagnostic capabilities while raising questions about privacy, bias, and accountability. Stakeholders debate appropriate guardrails.",
            "source": "Health Tech Review",
            "url": "https://example.com/ai-healthcare",
            "urlToImage": "https://via.placeholder.com/400x200/2196F3/ffffff?text=AI+Health",
            "publishedAt": (datetime.now() - timedelta(hours=42)).isoformat(),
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

