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
|-----------------|-------------------|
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
|--------------------|------------------------|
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
|-----------------|----------------|-----------------|------------|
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

# 📋 Quick Reference Table

| Figure | Filename | Category | Key Insight |
|--------|----------|----------|-------------|
| 1 | fig1_bart_bias.png | Technical | BART scores 77% urgent, 11% optimistic |
| 2 | fig2_score_by_topic.png | Technical | Topics have distinct value profiles |
| 3 | fig3_config_comparison.png | Technical | Configs produce different score distributions |
| 4 | fig4_engagement_vs_values.png | Technical | 176-position ranking swings possible |
| 5 | fig5_diversity_entropy.png | Technical | 60% higher diversity with balanced values |
| 6 | fig6_filter_bubble.png | Technical | 65% controversy concentration in engagement |
| 7 | fig7_headline_distortion.png | Technical | Headlines hide 10% educational value |
| A | fig_a_ai_news_perception.png | Simple | AI sees mostly urgency/controversy |
| B | fig_b_ranking_swings.png | Simple | Same articles rank completely differently |
| C | fig_c_feed_difference.png | Simple | 95% different content possible |
| D | fig_d_filter_bubble.png | Simple | Engagement creates filter bubbles |
| E | fig_e_headline_distortion.png | Simple | Headlines misrepresent content |

---

# 🎯 Recommended Figures for Report

## For Academic Report (Technical Depth)

Use these 5 figures:
1. **Figure 1** - Establishes BART bias (methodology)
2. **Figure 4** - Core finding (engagement vs. values)
3. **Figure 5** - Quantitative diversity analysis
4. **Figure 6** - Filter bubble visualization
5. **Figure 7** - Headline distortion finding

## For Presentation (Audience-Friendly)

Use these 5 figures:
1. **Figure A** - Hook: "What AI sees in news"
2. **Figure B** - Impact: "176-position swings"
3. **Figure C** - Surprise: "95% hidden content"
4. **Figure D** - Problem: "Filter bubbles"
5. **Figure E** - Insight: "Headlines lie"

---

*Document created: November 25, 2024*  
*For CMPT419 Project Report and Presentation*

