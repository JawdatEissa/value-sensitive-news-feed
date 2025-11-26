# Value-Sensitive News Feed

**Beyond Engagement: Implementing Value-Sensitive Design in News Aggregation Algorithms**

A news aggregation system that ranks articles based on **user-defined values** rather than engagement metrics.

![Visual Abstract](visual_abstract.png)

---

## 🎯 What This Project Does

Standard news algorithms optimize for clicks and engagement, leading to "doom-scrolling" and filter bubbles. This project reimagines news ranking by letting users explicitly control what values matter to them.

**Instead of:** Algorithm decides what's "engaging" → You see controversial/urgent content  
**With this system:** You choose your values → You see content that matches YOUR priorities

---

## 🔬 Key Research Findings

Analysis of **250 real news articles** revealed:

| Finding | Insight |
|---------|---------|
| **Mood Swing Effect** | Same articles can swing **176 positions** in ranking based on user values |
| **Ghost Data** | **72% of articles** never appear in Top 10, regardless of settings |
| **Topic Bias** | Politics is 90% Controversial, Education is 73% Educational |
| **Value Trade-offs** | Optimistic and Controversial are negatively correlated (r=-0.35) |

---

## ✨ Features

- 🤖 **Zero-Shot Classification**: BART-large-MNLI scores articles on 4 value dimensions
- 🎚️ **User-Controlled Values**: Real-time slider-based ranking (Optimistic, Educational, Urgent, Controversial)
- 📰 **Live News Data**: Pulls from NewsAPI across any topic
- 📊 **Transparent Scoring**: See why each article ranked where it did
- 🔄 **Instant Re-ranking**: Results update in real-time as you adjust sliders

---

## 🚀 Quick Start (One Command)

### Prerequisites
- Python 3.8+
- (Optional) NewsAPI key from https://newsapi.org/ - works without it using demo data

### Installation & Run

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/value-news-feed.git
cd value-news-feed

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Mac/Linux

# Install all dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

**That's it!** The app will open in your browser at `http://localhost:8501`

---

## 📖 How to Use

1. **Enter NewsAPI Key** (optional) - Leave blank to use demo data with 66 mock articles
2. **Search for a topic** - e.g., "Climate Change", "Technology", "Sports"
3. **Adjust the value sliders**:
   - **Optimistic**: Prioritize positive, solution-focused content
   - **Educational**: Prioritize informative, explanatory content
   - **Urgent**: Prioritize breaking news, time-sensitive content
   - **Controversial**: Prioritize debate-provoking, polarizing content
4. **Watch articles re-rank in real-time!**

### Presets
Use built-in presets for common scenarios:
- **Morning Motivation**: High Optimistic + Educational
- **Lifelong Learner**: High Educational, balanced others
- **Breaking News**: High Urgent + Controversial
- **Debate Club**: High Controversial + Educational

---

## 🏗️ System Architecture

```
┌─────────────┐      ┌─────────────────┐      ┌─────────────────┐
│ DATA LAYER  │      │ INTELLIGENCE    │      │ INTERFACE LAYER │
│             │      │ LAYER           │      │                 │
│ NewsAPI.org │ ──►  │ BART Zero-Shot  │ ──►  │ User Weights    │
│ 250 Articles│      │ Classification  │      │ w₁, w₂, w₃, w₄  │
│ 8 Topics    │      │ → 4 Scores      │      │ (Sliders)       │
└─────────────┘      └────────┬────────┘      └────────┬────────┘
                              │                        │
                              ▼                        ▼
                    ┌──────────────────────────────────────┐
                    │         SCORING FORMULA              │
                    │  Score = Σ(sᵢ × wᵢ) / Σ(wᵢ)         │
                    └──────────────────────────────────────┘
                                       │
                                       ▼
                              ┌─────────────────┐
                              │  RANKED FEED    │
                              │  (Sorted by     │
                              │   Final Score)  │
                              └─────────────────┘
```

---

## 📁 Project Structure

```
value-news-feed/
├── app.py                  # Main Streamlit application
├── classifier.py           # BART zero-shot scoring engine
├── data_loader.py          # NewsAPI integration + mock data
├── requirements.txt        # Python dependencies
├── visual_abstract.png     # System architecture diagram
│
├── analysis/               # Analysis results (JSON)
│   ├── scored_articles_dataset.json
│   ├── engagement_vs_values.json
│   └── ...
│
├── reports/figures/        # Generated visualizations
│   ├── fig1_bart_bias.png
│   ├── analysis_a1_ghost_by_topic.png
│   └── ...
│
├── scripts/                # Analysis & figure generation
│   ├── generate_figures.py
│   └── ...
│
├── tests/                  # Analysis scripts
│   ├── analysis_ghost_data.py
│   └── ...
│
└── docs/                   # Documentation
    ├── for_report/         # Academic report materials
    └── guides/             # User guides
```

---

## 📊 Sample Figures

### BART Model Bias
The AI scores news as 77% Urgent/Controversial but only 11% Optimistic:

![BART Bias](reports/figures/fig1_bart_bias.png)

### Ghost Data: What You Never See
72% of articles never appear in Top 10, regardless of your settings:

![Ghost Data](reports/figures/analysis_a1_ghost_by_topic.png)

---

## 🎓 Academic Context

**Course:** CMPT 419 - Human-Centered and Data-Centered AI/ML

This project operationalizes concepts from:
- **Human-Centered AI** (Shneiderman): High control + high automation
- **Value-Sensitive Design** (Zhu et al.): Embedding human values in algorithms
- **Data-Centric AI** (Mazumder): Same data, different outcomes based on evaluation criteria
- **Training Data Influence** (Hammoudeh & Lowd): Pre-trained model biases constrain user agency
- **Data Cascades** (Sambasivan): Upstream decisions propagate downstream

---

## 📝 Technical Details

### Zero-Shot Classification
Each article is scored by asking BART: "Is this text [Optimistic/Educational/Urgent/Controversial]?"

```python
# Scoring formula
Final_Score = (s₁×w₁ + s₂×w₂ + s₃×w₃ + s₄×w₄) / (w₁ + w₂ + w₃ + w₄)

# Where:
# s₁-s₄ = BART probability scores (0-100%)
# w₁-w₄ = User slider weights (0-100)
```

### Dependencies
| Package | Purpose |
|---------|---------|
| `streamlit` | Interactive web UI |
| `transformers` | BART model for classification |
| `torch` | PyTorch backend |
| `requests` | NewsAPI integration |
| `pandas` | Data manipulation |
| `matplotlib` | Static visualizations |
| `plotly` | Interactive charts |

---

## 🤔 Limitations

- **Training Data Bias**: BART learned "news = crisis" from its corpus, limiting optimistic scores
- **Western-Centric Values**: Value labels may not translate across cultures
- **No User Studies**: System not validated with real users yet
- **Doesn't Prevent Bubbles**: Users might over-optimize for single values

---

## 📄 License

MIT License - see [LICENSE](LICENSE) file

---

## 🙏 Acknowledgments

- **Course**: CMPT 419 - Human & Data-Centered AI (Simon Fraser University)
- **NewsAPI**: Real-time news data access
- **HuggingFace**: Pre-trained BART model
- **Course Readings**: Chancellor, Shneiderman, Sambasivan, Zhu, Mazumder, Hammoudeh & Lowd

---

**Built for a more value-aligned information ecosystem** 🌍
