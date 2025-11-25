"""
Value-Sensitive News Feed - Streamlit Application
A news ranking system that prioritizes user-defined values over engagement metrics.
"""

import streamlit as st
import pandas as pd
from datetime import datetime
from data_loader import fetch_news
from classifier import load_value_scorer, ValueScorer
import plotly.graph_objects as go

# Page configuration
st.set_page_config(
    page_title="Value-Sensitive News Feed",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 0.5rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .article-card {
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
        margin-bottom: 1.5rem;
        background-color: #ffffff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    .value-label {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .score-badge {
        display: inline-block;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        font-size: 1.1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">📰 Value-Sensitive News Feed</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Beyond Engagement: Rank news by your values, not clicks</div>', unsafe_allow_html=True)

# Sidebar - Controls
with st.sidebar:
    st.header("⚙️ Controls")
    
    # API Key input
    st.subheader("1️⃣ Data Source")
    api_key = st.text_input(
        "NewsAPI Key (optional, press Enter)",
        type="password",
        help="Get your free key at https://newsapi.org - Leave blank for demo mode with mock data",
        placeholder="Enter your API key or leave blank"
    )
    
    # Show API key status
    if api_key and len(api_key) > 10:
        st.success("✅ API key detected - Will fetch REAL news")
        
        # Add test button for API key
        if st.button("🧪 Test API Key", help="Quick test to verify your API key works"):
            with st.spinner("Testing API key..."):
                test_result = fetch_news("test", api_key=api_key, max_articles=1)
                if test_result['status'] == 'success' and test_result.get('articles'):
                    st.success("✅ API key works! Real news will be fetched.")
                elif test_result['status'] == 'error':
                    if '401' in test_result.get('message', ''):
                        st.error("❌ Invalid API key - Please check your key at newsapi.org")
                    elif '429' in test_result.get('message', ''):
                        st.warning("⚠️ API rate limit reached - Key works but you've hit daily limit")
                    else:
                        st.error(f"❌ API Error: {test_result.get('message', 'Unknown error')}")
                else:
                    st.warning("⚠️ API key might not be working correctly")
    elif api_key and len(api_key) <= 10:
        st.warning("⚠️ API key seems too short - Check your key")
    else:
        st.info("ℹ️ No API key - Using demo/mock data")
    
    # Topic search
    st.subheader("2️⃣ Topic Search")
    topic = st.text_input(
        "Search Topic",
        value="Technology",
        help="Enter any topic to search for news articles",
        placeholder="e.g., Climate Change, Politics, Sports"
    )
    
    # Value sliders
    st.subheader("3️⃣ Your Values")
    st.info("💡 Adjust sliders to prioritize what matters to you. Articles will re-rank in real-time!")
    
    # Define value dimensions
    value_definitions = {
        "Optimistic": "Hopeful, positive, solution-oriented content",
        "Educational": "Informative, explanatory, teaches something new",
        "Urgent": "Time-sensitive, breaking news, requires immediate attention",
        "Controversial": "Politically charged, polarizing, debate-inducing"
    }
    
    slider_values = {}
    for value, description in value_definitions.items():
        slider_values[value] = st.slider(
            f"{value}",
            min_value=0,
            max_value=100,
            value=50,
            help=description
        )
    
    # Fetch button
    st.markdown("---")
    fetch_button = st.button("🔍 Fetch & Score News", type="primary", use_container_width=True)
    
    # Info section
    st.markdown("---")
    st.caption("**About this project:**")
    st.caption("This system uses AI to score news articles against your chosen values. Unlike traditional algorithms that optimize for clicks, this lets YOU define what's important.")
    st.caption("Built for CMPT419 - Human & Data-Centered AI")

# Main content area
if fetch_button:
    # Create columns for status updates
    status_col = st.empty()
    
    with status_col.container():
        st.info("🔄 Fetching articles...")
    
    # Step 1: Fetch articles
    result = fetch_news(topic, api_key=api_key if api_key else None, max_articles=20)
    
    # Handle errors with fallback
    if result['status'] == 'error':
        st.warning(result['message'])
        if 'fallback_articles' in result:
            articles = result['fallback_articles']
            st.info("ℹ️ Using demo/mock articles instead of real news.")
        else:
            st.error("No articles available. Please try again.")
            st.stop()
    else:
        articles = result['articles']
        # Show clear message about data source
        if api_key and len(api_key) > 10:
            st.success(f"✅ {result['message']} (Using REAL NewsAPI data)")
        else:
            st.info(f"ℹ️ {result['message']} (Using demo/mock data - add API key for real news)")
    
    # Check if we have articles
    if not articles:
        st.error("No articles found. Please try a different topic.")
        st.stop()
    
    # Store in session state
    st.session_state['articles'] = articles
    st.session_state['fetched'] = True
    
    with status_col.container():
        st.info(f"🤖 Scoring {len(articles)} articles with AI model...")
    
    # Step 2: Load model and score articles
    try:
        scorer = load_value_scorer()
        value_labels = list(value_definitions.keys())
        
        # Score articles ONCE (this is the slow operation)
        scored_articles = scorer.score_articles(articles, value_labels, verbose=False)
        
        # IMPORTANT: Normalize scores to fix BART model bias
        # This ensures all value dimensions (Optimistic, Educational, Urgent, Controversial)
        # have equal influence potential, regardless of the model's natural scoring bias
        scored_articles = ValueScorer.normalize_scores(scored_articles, value_labels)
        
        st.session_state['scored_articles'] = scored_articles
        st.session_state['value_labels'] = value_labels
        
        status_col.empty()
        st.success(f"✅ Successfully scored and normalized {len(scored_articles)} articles!")
        
    except Exception as e:
        st.error(f"❌ Error loading model: {str(e)}")
        st.info("Make sure you have sufficient disk space (~2GB) and internet connection for first-time model download.")
        st.stop()

# Display articles if we have them
if st.session_state.get('fetched', False) and st.session_state.get('scored_articles'):
    scored_articles = st.session_state['scored_articles']
    value_labels = st.session_state['value_labels']
    
    # Rank articles based on current slider values (FAST operation)
    ranked_articles = ValueScorer.rank_articles(scored_articles.copy(), slider_values)
    
    # Summary metrics
    st.markdown("---")
    
    # Add data source badge
    if api_key and len(api_key) > 10:
        st.success("📡 Data Source: **REAL NEWS** from NewsAPI")
    else:
        st.info("🎭 Data Source: **DEMO/MOCK DATA** (add API key for real news)")
    
    # Calculate statistics for context
    all_scores = [a['weighted_score'] for a in ranked_articles]
    avg_score = sum(all_scores) / len(all_scores)
    max_score = max(all_scores)
    min_score = min(all_scores)
    score_spread = max_score - min_score
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📊 Total Articles", len(ranked_articles))
    with col2:
        st.metric("🏆 Top Match", f"{max_score:.0f}/100", 
                  help="Highest scoring article for your preferences")
    with col3:
        st.metric("📈 Avg Relevance", f"{avg_score:.0f}/100",
                  help="Average match score - lower is normal for diverse datasets")
    with col4:
        st.metric("📊 Score Spread", f"{score_spread:.0f}",
                  help="Range between best and worst match - higher = better discrimination")
    
    # Add context about scores
    st.caption(f"💡 **Score interpretation:** Top article matches your values at {max_score:.0f}%. Scores show relative relevance, not article quality. A {score_spread:.0f}-point spread means the algorithm is effectively distinguishing articles based on your preferences.")
    
    st.markdown("---")
    
    # Display ranked articles
    st.subheader(f"📰 Results: {len(ranked_articles)} Articles Ranked by Your Values")
    
    for idx, article in enumerate(ranked_articles):
        with st.container():
            # Article card
            col_img, col_content = st.columns([1, 3])
            
            with col_img:
                # Display image
                try:
                    st.image(article['urlToImage'], use_container_width=True)
                except:
                    st.markdown("🖼️ _No image_")
            
            with col_content:
                # Rank and score badge with context
                score = article["weighted_score"]
                # Add contextual label based on position and score
                if idx == 0:
                    context_label = "🥇 TOP MATCH"
                elif idx < 3:
                    context_label = "🥈 Top 3"
                elif score >= avg_score + (score_spread * 0.25):
                    context_label = "⬆️ Above Avg"
                elif score <= avg_score - (score_spread * 0.25):
                    context_label = "⬇️ Below Avg"
                else:
                    context_label = "➖ Average"
                
                st.markdown(f"**#{idx + 1}** {context_label} &nbsp; " + 
                           f'<span class="score-badge">Match: {score:.0f}/100</span>',
                           unsafe_allow_html=True)
                
                # Title (linked)
                st.markdown(f"### [{article['title']}]({article['url']})")
                
                # Metadata
                source = article.get('source', 'Unknown')
                published = article.get('publishedAt', '')
                if published:
                    try:
                        pub_date = datetime.fromisoformat(published.replace('Z', '+00:00'))
                        time_str = pub_date.strftime('%b %d, %Y %I:%M %p')
                    except:
                        time_str = published
                else:
                    time_str = "Unknown date"
                
                st.caption(f"**{source}** • {time_str}")
                
                # Description
                st.write(article.get('description', 'No description available.'))
                
                # Value scores breakdown
                st.markdown("**Value Breakdown:**")
                
                value_scores = article.get('value_scores', {})
                
                # Create mini bar chart for value scores
                fig = go.Figure()
                
                colors = ['#667eea', '#764ba2', '#f093fb', '#4facfe']
                
                for i, (label, score) in enumerate(value_scores.items()):
                    percentage = score * 100
                    user_weight = slider_values.get(label, 50)
                    
                    # Highlight values that user prioritized
                    opacity = 0.5 if user_weight < 30 else (0.8 if user_weight < 70 else 1.0)
                    
                    fig.add_trace(go.Bar(
                        x=[percentage],
                        y=[label],
                        orientation='h',
                        name=label,
                        marker=dict(color=colors[i % len(colors)], opacity=opacity),
                        text=f"{percentage:.1f}%",
                        textposition='inside',
                        hovertemplate=f'<b>{label}</b><br>Model Score: {percentage:.1f}%<br>Your Weight: {user_weight}%<extra></extra>'
                    ))
                
                fig.update_layout(
                    height=150,
                    margin=dict(l=0, r=0, t=0, b=0),
                    showlegend=False,
                    xaxis=dict(range=[0, 100], title="AI Confidence (%)"),
                    yaxis=dict(title=""),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(0,0,0,0)',
                )
                
                st.plotly_chart(fig, use_container_width=True, key=f"chart_{idx}")
            
            st.markdown("---")
    
    # Export option
    st.subheader("💾 Export Results")
    
    # Create DataFrame for export
    export_data = []
    for idx, article in enumerate(ranked_articles):
        row = {
            'Rank': idx + 1,
            'Title': article['title'],
            'Source': article.get('source', ''),
            'URL': article['url'],
            'Weighted Score': article['weighted_score'],
        }
        # Add individual value scores
        for label in value_labels:
            row[f'{label} Score'] = article.get('value_scores', {}).get(label, 0) * 100
        
        export_data.append(row)
    
    df = pd.DataFrame(export_data)
    
    # Download button
    csv = df.to_csv(index=False)
    st.download_button(
        label="📥 Download as CSV",
        data=csv,
        file_name=f"news_ranked_{topic.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )

else:
    # Initial state - show instructions
    st.markdown("""
    ## 👋 Welcome! Here's how to get started:
    
    ### 1️⃣ Choose Your Data Source
    - **Have a NewsAPI key?** Enter it in the sidebar for real-time news
    - **No API key?** No problem! Leave it blank to use demo articles
    - Get a free key at [newsapi.org](https://newsapi.org) (takes 30 seconds)
    
    ### 2️⃣ Search for a Topic
    - Enter any topic you're interested in: "Climate Change", "Artificial Intelligence", "Sports", etc.
    
    ### 3️⃣ Define Your Values
    - **Optimistic (0-100)**: How much do you want positive, hopeful news?
    - **Educational (0-100)**: How much do you value learning something new?
    - **Urgent (0-100)**: Do you want breaking news or evergreen content?
    - **Controversial (0-100)**: Are you interested in polarizing debates?
    
    ### 4️⃣ Click "Fetch & Score News"
    - The AI will analyze each article against your values
    - Articles will rank based on YOUR priorities, not engagement metrics
    - Adjust the sliders anytime to see articles re-rank instantly!
    
    ---
    
    ## 🎯 The Key Insight
    
    Traditional news algorithms optimize for **clicks and engagement**, often leading to:
    - Sensationalist headlines ("You won't believe...")
    - Doom-scrolling and anxiety
    - Filter bubbles that reinforce existing beliefs
    
    This system is different. It lets **YOU** decide what makes news valuable.
    
    - Want hope? Crank up "Optimistic"
    - Want depth? Maximize "Educational"  
    - Want urgency? Prioritize "Urgent"
    
    **Same dataset, different outcomes** - that's the power of Value-Sensitive Design.
    
    ---
    
    ## 🧠 What's Happening Behind the Scenes?
    
    1. **Data Layer**: Fetches articles from NewsAPI
    2. **AI Layer**: Uses Facebook's BART model (zero-shot classification) to score articles
    3. **Your Layer**: Sliders weight the AI scores to create personalized rankings
    
    This demonstrates **Human-Centered AI**: High automation (AI scoring) + High control (you set the values).
    
    ---
    
    ### 📚 Academic Context
    
    This project operationalizes research from:
    - **Shneiderman (2020)**: Human-centered AI framework
    - **Zhu et al. (2018)**: Value-sensitive algorithm design
    - **Chancellor (2023)**: Human-centered ML practices
    - **Mazumder et al. (2023)**: Data-centric AI evaluation
    
    Built for **CMPT419: Human & Data-Centered AI**
    
    ---
    
    **Ready?** Enter your topic and values in the sidebar, then click "Fetch & Score News"! 🚀
    """)
    
    # Show example value configurations
    st.markdown("### 💡 Example Value Configurations to Try")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.info("""
        **🌅 "Morning Motivation"**
        - Optimistic: 100
        - Educational: 70
        - Urgent: 20
        - Controversial: 10
        
        _Start your day with hope!_
        """)
    
    with col2:
        st.warning("""
        **🚨 "News Junkie"**
        - Optimistic: 30
        - Educational: 40
        - Urgent: 100
        - Controversial: 80
        
        _Breaking news and hot takes_
        """)
    
    with col3:
        st.success("""
        **📚 "Lifelong Learner"**
        - Optimistic: 60
        - Educational: 100
        - Urgent: 20
        - Controversial: 30
        
        _Deep dives and explainers_
        """)

