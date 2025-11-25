# 📊 Complete Figure Descriptions for Report

**Purpose:** Comprehensive descriptions of ALL figures generated for this project.  
**For:** Gemini AI report writing assistance.

---

## 📁 Figure Organization

```
reports/figures/
├── [Main Technical Figures] - 7 figures from 250 real articles
├── simple_insights/         - 5 presentation-ready figures
└── old_mock_data_figures/   - 6 archived figures (33 mock articles)
```

---

# PART 1: Main Technical Figures (250 Real Articles)

These are the primary research figures based on 250 real news articles fetched from NewsAPI.

---

## Figure 1: BART Model Bias Analysis

**Filename:** `reports/figures/fig1_bart_bias.png`

### Description

A horizontal bar chart showing the average raw scores from the BART zero-shot classification model across four value dimensions: Optimistic, Educational, Urgent, and Controversial.

### What It Shows

- The BART model (facebook/bart-large-mnli) assigns significantly higher scores to "Urgent" and "Controversial" content
- "Optimistic" content receives the lowest average scores
- This reveals inherent bias in how the pre-trained model perceives news content

### Key Data Points

| Value Dimension | Average Raw Score |
| --------------- | ----------------- |
| Optimistic      | ~11%              |
| Educational     | ~21%              |
| Urgent          | ~77%              |
| Controversial   | ~78%              |

### Relevance to Report

This figure demonstrates **training data influence** - how pre-trained models inherit biases from their training corpus. BART was trained on internet text where crisis/controversy is overrepresented compared to hopeful content. This is NOT a bug but a reflection of real-world news patterns.

---

## Figure 2: Score Distribution by Topic

**Filename:** `reports/figures/fig2_score_by_topic.png`

### Description

A grouped bar chart or heatmap showing how different news topics (technology, business, health, entertainment, sports, science) score across the four value dimensions.

### What It Shows

- Different news categories have distinct value profiles
- Technology/Science articles score higher on Educational
- Entertainment/Sports score higher on Optimistic
- Political/Business news scores higher on Controversial

### Key Insight

News topic inherently influences value perception. A user seeking "Educational" content will naturally see more science/tech articles surface, demonstrating how value-sensitive ranking creates coherent thematic feeds.

### Relevance to Report

Demonstrates **data-centric AI** principles - the same algorithm produces different outputs based on input data characteristics. Users don't need different algorithms; they need control over which data characteristics are prioritized.

---

## Figure 3: Configuration Comparison

**Filename:** `reports/figures/fig3_config_comparison.png`

### Description

A comparison chart showing weighted scores across different user configurations (Morning Motivation, Lifelong Learner, Breaking News, Debate Club, Balanced).

### What It Shows

- Each configuration produces distinctly different score distributions
- "Morning Motivation" (high Optimistic weight) produces lower average scores due to scarcity of optimistic content
- "Breaking News" (high Urgent weight) produces highest average scores because urgent content is abundant

### Key Data Points

| Configuration      | Average Weighted Score |
| ------------------ | ---------------------- |
| Breaking News      | ~75%                   |
| Debate Club        | ~70%                   |
| Balanced           | ~45%                   |
| Lifelong Learner   | ~35%                   |
| Morning Motivation | ~30%                   |

### Relevance to Report

This validates the system design - different user values produce measurably different outcomes. The low scores for "Morning Motivation" aren't a failure; they honestly reflect that optimistic news is rare, giving users an accurate picture of their information diet.

---

## Figure 4: Engagement vs. Value-Sensitive Ranking

**Filename:** `reports/figures/fig4_engagement_vs_values.png`

### Description

A dual-panel figure comparing article rankings under engagement-optimized algorithms versus value-sensitive algorithms.

### What It Shows

**Panel 1:** Articles that get BURIED by engagement algorithms but SURFACED by value-sensitive ranking

- Educational/Optimistic content often ranks 150+ positions higher with values

**Panel 2:** Articles that engagement algorithms PROMOTE but values DEMOTE

- Controversial/Urgent content often drops 100+ positions when values change

### Key Data Points

- Maximum ranking swing: 176 positions
- Average position change: 80+ positions
- Top 20 overlap between engagement and value feeds: Only 5-20%

### Relevance to Report

This is the core finding demonstrating **user agency** in algorithmic systems. The same content corpus produces radically different feeds based on ranking criteria. Users CAN control their information diet if given the tools.

---

## Figure 5: Diversity Entropy Analysis

**Filename:** `reports/figures/fig5_diversity_entropy.png`

### Description

A bar chart showing Shannon entropy values for different user configurations, measuring how evenly content is distributed across value dimensions.

### What It Shows

- Higher entropy = more diverse content across all value dimensions
- "Balanced" configuration achieves highest entropy (~1.9)
- Engagement-optimized has lowest entropy (~1.2) - concentrated in Controversial/Urgent
- Value-sensitive configurations allow users to choose their diversity level

### Key Insight

Entropy quantifies the "filter bubble" effect. Lower entropy means more homogeneous content. Users seeking balanced information diets can achieve 60% higher diversity than engagement-optimized feeds.

### Relevance to Report

Provides quantitative evidence for the **filter bubble problem** and demonstrates that value-sensitive design can mitigate it. This connects to algorithmic accountability and the right to diverse information.

---

## Figure 6: Filter Bubble Visualization

**Filename:** `reports/figures/fig6_filter_bubble.png`

### Description

Pie charts or stacked bar charts showing content concentration (what percentage of top-ranked articles belong to each value dimension) under different configurations.

### What It Shows

- Engagement-Optimized: 65% Controversial, 25% Urgent, minimal Educational/Optimistic
- Balanced Values: ~25% each category
- Morning Motivation: 40%+ Optimistic (even though it's rare in raw data)

### Key Insight

The "bubble" is visible: engagement algorithms create severe content concentration. Value-sensitive design lets users deliberately pop or reshape their bubble.

### Relevance to Report

Visualizes the abstract concept of filter bubbles in concrete terms. Shows that user control over ranking criteria directly translates to control over content diversity.

---

## Figure 7: Headline vs. Full-Text Scoring

**Filename:** `reports/figures/fig7_headline_distortion.png`

### Description

A comparison chart showing how articles score when only headlines are analyzed versus when full text (headline + description) is analyzed.

### What It Shows

- Headlines systematically underrepresent Educational value (~10% lower)
- Headlines slightly overrepresent Controversial value
- Average total distortion: ~42% across all dimensions
- Headlines are optimized for clicks, not accuracy

### Key Data Points

| Value Dimension | Headline Score | Full-Text Score | Distortion |
| --------------- | -------------- | --------------- | ---------- |
| Optimistic      | ~9%            | ~11%            | -2%        |
| Educational     | ~15%           | ~25%            | -10%       |
| Urgent          | ~75%           | ~77%            | -2%        |
| Controversial   | ~80%           | ~78%            | +2%        |

### Relevance to Report

Has implications for **data quality in AI systems**. Systems that only analyze headlines (like many social media previews) will systematically misrepresent content. Our system analyzes full content for more accurate value assessment.

---

# PART 2: Simple Insight Figures (Presentation-Ready)

These are simplified, audience-friendly versions designed for presentations.

---

## Figure A: What News Looks Like to AI

**Filename:** `reports/figures/simple_insights/fig_a_ai_news_perception.png`

### Description

A clean horizontal bar chart showing BART's average scores. Simplified version of Figure 1.

### Key Message

"AI finds 77% urgency but only 11% hope in news."

### Use Case

Opening slide to establish the problem - news content is inherently skewed toward negativity.

---

## Figure B: Same Articles, Different Feed

**Filename:** `reports/figures/simple_insights/fig_b_ranking_swings.png`

### Description

Visual showing how individual articles jump positions when ranking criteria change from engagement to values.

### Key Message

"One article jumped 176 positions when user values changed."

### Use Case

Demonstrates that user control is technically feasible and meaningful.

---

## Figure C: How Different Is Your Feed?

**Filename:** `reports/figures/simple_insights/fig_c_feed_difference.png`

### Description

Horizontal bars showing percentage of unique content in value-sensitive feeds vs. engagement feeds.

### Key Message

"Up to 95% of your feed could be content that engagement algorithms hide."

### Use Case

Quantifies the hidden opportunity cost of engagement-optimized feeds.

---

## Figure D: The Filter Bubble Problem

**Filename:** `reports/figures/simple_insights/fig_d_filter_bubble.png`

### Description

Side-by-side pie charts comparing content distribution: Engagement (bubble) vs. Balanced (diverse).

### Key Message

"Engagement creates 65% controversy concentration. You can choose balance."

### Use Case

Visualizes filter bubbles and demonstrates the solution.

---

## Figure E: Headlines Lie About Content

**Filename:** `reports/figures/simple_insights/fig_e_headline_distortion.png`

### Description

Grouped bar chart comparing headline-only vs. full-text scoring.

### Key Message

"Headlines underrepresent educational content by ~10%."

### Use Case

Shows why scroll-based interfaces create anxiety and why full-text analysis matters.

---

# PART 3: Archived Figures (Old Mock Data)

These figures were generated from 33 mock articles before we collected real data. Kept for reference but NOT used in the final report.

---

## Old Figure 2: Correlation Heatmap

**Filename:** `reports/figures/old_mock_data_figures/fig2_correlation_heatmap.png`

### Description

Heatmap showing correlations between value dimensions in mock data.

### Status

**ARCHIVED** - Replaced by real data analysis. Sample size too small for valid correlations.

---

## Old Figure 3: Persona Distribution

**Filename:** `reports/figures/old_mock_data_figures/fig3_persona_distribution.png`

### Description

Distribution of scores across user personas with mock data.

### Status

**ARCHIVED** - Replaced by fig3_config_comparison.png with real data.

---

## Old Figure 4: Ranking Volatility

**Filename:** `reports/figures/old_mock_data_figures/fig4_ranking_volatility.png`

### Description

Analysis of how rankings change with slider adjustments.

### Status

**ARCHIVED** - Replaced by engagement vs. values analysis with real data.

---

## Old Figure 5: Engagement vs. Values

**Filename:** `reports/figures/old_mock_data_figures/fig5_engagement_vs_values.png`

### Description

Early version of engagement comparison with mock data.

### Status

**ARCHIVED** - Replaced by fig4_engagement_vs_values.png with 250 real articles.

---

## Old Figure 6: Diversity Analysis

**Filename:** `reports/figures/old_mock_data_figures/fig6_diversity_analysis.png`

### Description

Diversity metrics from mock data.

### Status

**ARCHIVED** - Replaced by fig5_diversity_entropy.png and fig6_filter_bubble.png.

---

## Old Figure 7: Config Performance

**Filename:** `reports/figures/old_mock_data_figures/fig7_config_performance.png`

### Description

Performance comparison across configurations with mock data.

### Status

**ARCHIVED** - Replaced by fig3_config_comparison.png with real data.

---

# PART 4: Deep Analysis Figures (NEW)

These are additional analyses providing deeper insights for the report.

---

## Analysis A: Ghost Data Deep Dive (4 Separate Figures)

The Ghost Data analysis is split into 4 separate figures for clarity.

### Overview Statistics

| Metric                | Value       |
| --------------------- | ----------- |
| Total Articles        | 250         |
| Visible Articles      | 69 (27.6%)  |
| Ghost Articles        | 181 (72.4%) |
| Configurations Tested | 1,019       |

---

### Figure A1: Ghost Articles by Topic

**Filename:** `reports/figures/analysis_a1_ghost_by_topic.png`

#### Description

A horizontal bar chart showing what percentage of articles from each news topic are "invisible" (never appear in Top 10).

#### What It Shows

| Topic            | Ghost % | Interpretation                   |
| ---------------- | ------- | -------------------------------- |
| Science Research | 84%     | Most invisible - research hidden |
| Politics         | 80%     | High controversy, but crowded    |
| Climate Change   | 80%     | Urgent but outcompeted           |
| Technology       | 78%     | High volume, many hidden         |
| Sports           | 75%     | Moderate visibility              |
| Health           | 71%     | Near average                     |
| Economy/Business | 70%     | Slightly better than average     |
| **Education**    | **20%** | **Most visible - 80% surface!**  |

#### Key Insight

> **"Science Research articles are 84% invisible - the most hidden of all topics. Meanwhile, Education articles are 80% visible. This isn't algorithmic bias - Education articles score high on the Educational dimension that users can prioritize."**

#### Why This Matters

- The topic with the most "research value" (Science Research) is the most hidden
- Education articles dominate because they score 73% on Educational dimension
- This reveals a tension: valuable research content is algorithmically suppressed

---

### Figure A2: Score Profiles - Visible vs Ghost

**Filename:** `reports/figures/analysis_a2_score_profiles.png`

#### Description

A grouped bar chart comparing average scores for visible articles vs ghost articles across all four value dimensions.

#### What It Shows

| Dimension     | Visible Avg | Ghost Avg | Difference |
| ------------- | ----------- | --------- | ---------- |
| Optimistic    | 18%         | 8%        | +10%       |
| Educational   | 41%         | 14%       | **+27%**   |
| Urgent        | 83%         | 74%       | +9%        |
| Controversial | 86%         | 75%       | +11%       |

#### Key Insight

> **"Visible articles score 27% HIGHER on the Educational dimension. This is the biggest differentiator - articles that teach or inform have a significant advantage in reaching users."**

#### Why This Matters

- Educational value is the strongest predictor of visibility
- Optimistic content also helps (+10%)
- Simply being Urgent or Controversial isn't enough - everyone has that

---

### Figure A3: Why Are Articles Invisible?

**Filename:** `reports/figures/analysis_a3_why_invisible.png`

#### Description

A pie chart categorizing the 181 ghost articles by WHY they are invisible.

#### What It Shows

| Category                                | Count | Percentage |
| --------------------------------------- | ----- | ---------- |
| High Controversial, low everything else | 98    | **54%**    |
| Other moderate patterns                 | 46    | 25%        |
| High Urgent, low everything else        | 13    | 7%         |
| Mediocre on ALL dimensions              | 12    | 7%         |
| Very low Educational value              | 12    | 7%         |

#### Key Insight

> **"54% of invisible articles are 'one-dimensional' - they score high on Controversial but low on everything else. They get outcompeted by articles that score well across MULTIPLE values."**

#### Why This Matters

- Being controversial alone isn't enough to surface
- Multi-dimensional value profiles win the ranking game
- This explains why "doom scroll" content (just controversial) actually loses to richer content

---

### Figure A4: Hidden Gems

**Filename:** `reports/figures/analysis_a4_hidden_gems.png`

#### Description

A bar chart showing the top 10 "hidden gems" - articles with high Educational or Optimistic scores that NEVER appear in Top 10.

#### Sample Hidden Gems

| Article Title                                             | Educational | Optimistic |
| --------------------------------------------------------- | ----------- | ---------- |
| "Beyond Ultra-Processed Foods: Can Farmers Fix Health..." | 77%         | 9%         |
| "What has 11 questions and makes you feel smart?"         | 74%         | 11%        |
| "Don't obsess over 8 hours sleep: Health tips..."         | 74%         | 9%         |
| "Everything a sports dietitian eats to fuel her day..."   | 70%         | 15%        |
| "3 CEOs on driverless tech challenged my assumptions..."  | 69%         | 5%         |

#### Key Insight

> **"We found 37 'hidden gems' - articles with 60%+ Educational value (health tips, science explainers, how-to guides) that NEVER appear in Top 10. The ranking ceiling creates invisible quality content."**

#### Why This Matters

- High-quality educational content exists but is algorithmically suppressed
- These articles would benefit users seeking to learn
- The Top 10 limit creates an artificial ceiling that hides valuable content

---

### Analysis A: Key Quotable Insights for Report

Use these quotes in your academic report:

1. > "72% of articles are algorithmically invisible across 1000+ user configurations - proving the Data Cascades problem exists even in value-sensitive systems."

2. > "Science Research is 84% invisible, while Education is 80% visible. The algorithm doesn't create this bias - it reflects that Education articles score 27% higher on the Educational dimension."

3. > "54% of ghost articles are one-dimensional - high on Controversial but low on everything else. They get outcompeted by multi-dimensional content."

4. > "We identified 37 'hidden gems' with 60%+ Educational value that never surface. The ranking ceiling creates invisible quality content."

---

## Analysis C: Topic-Specific Bias Heatmap

**Filename:** `reports/figures/analysis_c_topic_bias_heatmap.png`

### Description

A heatmap showing average scores for each news topic across all four value dimensions. Each cell shows the percentage score.

### What It Shows

| Topic            | Most Biased Toward                              |
| ---------------- | ----------------------------------------------- |
| Education        | Educational (73.4%)                             |
| Politics         | Controversial (90.2%)                           |
| Climate Change   | Urgent (83.5%)                                  |
| Economy/Business | Optimistic (19.3%)                              |
| Sports           | Educational (26.3%) - least controversial topic |

### Key Data Points

- **Education articles:** 73.4% Educational (highest of any topic)
- **Politics articles:** 90.2% Controversial (highest of any topic)
- **Climate Change:** 83.5% Urgent (highest urgency)
- **All topics:** Universally high in Controversial and Urgent

### Key Insight

**"Topic inherently determines value profile - Politics is 90% Controversial, Education is 73% Educational"**

### Relevance to Report

This proves **Data-Centric AI** principles:

- The same AI algorithm produces different outputs based on input data characteristics
- Users seeking "Educational" content will naturally see more education/science articles
- The algorithm doesn't create bias - it reflects the bias inherent in news content itself

---

## Analysis D: Value Trade-offs (Correlation Analysis)

**Filename:** `reports/figures/analysis_d_tradeoffs.png`

### Description

A two-panel figure:

- **Panel A:** Correlation heatmap showing relationships between all four value dimensions
- **Panel B:** Scatter plot of Optimistic vs Urgent scores with trend line

### What It Shows

| Correlation Pair           | Value  | Meaning                             |
| -------------------------- | ------ | ----------------------------------- |
| Optimistic ↔ Urgent        | -0.12  | Weak negative (trade-off exists)    |
| Optimistic ↔ Controversial | -0.35  | Moderate negative (clear trade-off) |
| Urgent ↔ Controversial     | +0.52  | Strong positive (appear together)   |
| Educational ↔ others       | Near 0 | Independent dimension               |

### Key Data Points

- **Strongest trade-off:** Optimistic vs Controversial (r = -0.35)
- **Strongest correlation:** Urgent vs Controversial (r = +0.52)
- **Most independent:** Educational (low correlation with all others)

### Key Insight

**"Optimistic and Controversial are negatively correlated (r=-0.35). Urgent and Controversial appear together (r=+0.52). Users must make real trade-offs."**

### Relevance to Report

This proves the concept of **Value Tensions** in Value-Sensitive Design:

- Users cannot maximize all values simultaneously
- Choosing optimism means accepting less controversy
- Breaking news (Urgent) tends to be controversial
- Educational content is relatively independent - users can add it without trade-offs

---

# 📋 Quick Reference Table

| Figure         | Filename                          | Category  | Key Insight                                                     |
| -------------- | --------------------------------- | --------- | --------------------------------------------------------------- |
| 1              | fig1_bart_bias.png                | Technical | BART scores 77% urgent, 11% optimistic                          |
| 2              | fig2_score_by_topic.png           | Technical | Topics have distinct value profiles                             |
| 3              | fig3_config_comparison.png        | Technical | Configs produce different score distributions                   |
| 4              | fig4_engagement_vs_values.png     | Technical | 176-position ranking swings possible                            |
| 5              | fig5_diversity_entropy.png        | Technical | 60% higher diversity with balanced values                       |
| 6              | fig6_filter_bubble.png            | Technical | 65% controversy concentration in engagement                     |
| 7              | fig7_headline_distortion.png      | Technical | Headlines hide 10% educational value                            |
| A              | fig_a_ai_news_perception.png      | Simple    | AI sees mostly urgency/controversy                              |
| B              | fig_b_ranking_swings.png          | Simple    | Same articles rank completely differently                       |
| C              | fig_c_feed_difference.png         | Simple    | 95% different content possible                                  |
| D              | fig_d_filter_bubble.png           | Simple    | Engagement creates filter bubbles                               |
| E              | fig_e_headline_distortion.png     | Simple    | Headlines misrepresent content                                  |
| **A1**         | analysis_a1_ghost_by_topic.png    | Deep      | **Science Research 84% invisible, Education 80% visible**       |
| **A2**         | analysis_a2_score_profiles.png    | Deep      | **Visible articles score 27% higher on Educational**            |
| **A3**         | analysis_a3_why_invisible.png     | Deep      | **54% of ghosts are one-dimensional (high Controversial only)** |
| **A4**         | analysis_a4_hidden_gems.png       | Deep      | **37 hidden gems with 60%+ Educational never appear**           |
| **Analysis C** | analysis_c_topic_bias_heatmap.png | Deep      | **Politics is 90% Controversial**                               |
| **Analysis D** | analysis_d_tradeoffs.png          | Deep      | **Optimistic vs Controversial = -0.35 trade-off**               |

---

# 🎯 Recommended Figures for Report

## For Academic Report (Technical Depth) - 11 figures

Use these figures:

1. **Figure 1** - Establishes BART bias (methodology)
2. **Figure 4** - Core finding (engagement vs. values)
3. **Figure 5** - Quantitative diversity analysis
4. **Figure 6** - Filter bubble visualization
5. **Figure 7** - Headline distortion finding
6. **A1** - Ghost Data by Topic (Science Research 84% invisible)
7. **A2** - Score Profiles (Educational +27% for visible)
8. **A3** - Why Invisible (54% one-dimensional)
9. **A4** - Hidden Gems (37 high-quality articles hidden)
10. **Analysis C** - Topic Bias Heatmap (Data-Centric AI proof)
11. **Analysis D** - Value Trade-offs (Value Tensions proof)

## For Presentation (Audience-Friendly) - 5 figures

Use these figures:

1. **Figure A** - Hook: "What AI sees in news"
2. **Figure B** - Impact: "176-position swings"
3. **Figure C** - Surprise: "95% hidden content"
4. **Figure D** - Problem: "Filter bubbles"
5. **Figure E** - Insight: "Headlines lie"

## Ghost Data Deep Dive (4 figures with quotable insights)

| Figure | Key Quotable Insight                                                                  |
| ------ | ------------------------------------------------------------------------------------- |
| **A1** | "Science Research is 84% invisible, while Education is 80% visible"                   |
| **A2** | "Visible articles score 27% HIGHER on Educational dimension"                          |
| **A3** | "54% of ghost articles are one-dimensional - high Controversial, low everything else" |
| **A4** | "37 hidden gems with 60%+ Educational value NEVER appear in Top 10"                   |

## Other Deep Analysis Figures

1. **Analysis C** - "Politics is 90% Controversial, Education is 73% Educational"
2. **Analysis D** - "Optimistic vs Controversial = -0.35 trade-off confirmed"

---

_Document created: November 25, 2024_  
_For CMPT419 Project Report and Presentation_
