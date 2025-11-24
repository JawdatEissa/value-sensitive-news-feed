# Value-Sensitive News Feed

**Beyond Engagement: Implementing Value-Sensitive Design in News Aggregation Algorithms**

A news aggregation system that ranks articles based on **user-defined values** rather than engagement metrics.

---

## 🎯 Project Vision

Standard news algorithms optimize for clicks and engagement, often leading to "doom-scrolling" and filter bubbles. This project reimagines news ranking by allowing users to explicitly control what values matter to them—Optimism, Educational Value, Urgency, or Controversy—using AI-powered semantic scoring.

## ✨ Features

- 🤖 **Zero-Shot Classification**: Uses BART-large-MNLI to semantically score articles
- 🎚️ **User-Controlled Values**: Real-time slider-based ranking controls
- 📰 **Live News Data**: Pulls from NewsAPI across any topic
- 📊 **Transparent Scoring**: Visual breakdown of why each article ranked where it did
- 🔄 **Instant Re-ranking**: Results update in real-time as you adjust values

## 🏗️ Architecture

```
NewsAPI → Value Scoring Engine (BART) → User Interface (Streamlit)
```

1. **Data Layer**: Fetch articles from NewsAPI
2. **Intelligence Layer**: Score articles against value dimensions using zero-shot classification
3. **Interface Layer**: Interactive Streamlit dashboard with value sliders

## 🚀 Installation

### Prerequisites
- Python 3.8+
- NewsAPI key (free at https://newsapi.org/)

### Setup

```bash
# Clone the repository
git clone <your-repo-url>
cd value-news-feed

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure API key
copy .env.example .env
# Edit .env and add your NewsAPI key
```

## 📖 Usage

```bash
# Run the Streamlit app
streamlit run app.py
```

Then:
1. Enter your NewsAPI key (or leave blank for mock data)
2. Search for a topic (e.g., "Climate Change", "Technology")
3. Adjust the value sliders to prioritize what matters to you
4. Watch articles re-rank in real-time!

## 🎓 Connection to Course Concepts

This project operationalizes:
- **Human-Centered AI** (Shneiderman): High control + high automation
- **Value-Sensitive Design** (Zhu et al.): Embedding human values in algorithms
- **Data-Centric AI** (Mazumder): Same data, different outcomes based on values
- **Training Data Influence** (Hammoudeh & Lowd): Acknowledging pre-trained model biases

## 📊 Key Findings

The "Mood Swing" experiment demonstrates how the same dataset produces radically different realities:
- **Optimism = 100**: "Solar innovations could reverse climate change"
- **Urgency = 100**: "Climate catastrophe: Scientists warn of tipping points"

This reveals the power of algorithmic ranking in shaping our information environment.

## 🤔 Limitations & Future Work

**Current Limitations:**
- Assumes users know their own values
- BART model may have biases from training data
- Value labels are Western-centric
- Doesn't prevent filter bubbles (users might over-optimize)

**Future Directions:**
- Personalized value presets
- Multi-stakeholder perspectives (CARE principles)
- Longitudinal study: Do user values change over time?
- User studies to validate value labels

## 📝 Technical Details

**Zero-Shot Classification Formula:**

```
FinalScore = Σ(P(value_i | article) × w_i)
where w_i = slider_value_i / 100
```

**Libraries Used:**
- `streamlit`: Interactive UI
- `transformers`: BART model for zero-shot classification
- `requests`: NewsAPI integration
- `pandas`: Data manipulation
- `plotly`: Visualizations

## 📄 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Course: CMPT419 - Human & Data-Centered AI
- NewsAPI for data access
- HuggingFace for pre-trained models
- Course readings that inspired this work

---

**Built with ❤️ for a more value-aligned information ecosystem**

