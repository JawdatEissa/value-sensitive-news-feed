# Experimental Results - Value-Sensitive News Feed

This document contains the experimental protocol and results for the "Results" section of the academic report.

## Experiment 1: The "Mood Swing" Test

### Objective
Demonstrate that the same dataset produces radically different rankings based on user-defined values.

### Protocol
1. Search topic: **"Climate Change"**
2. Fetch 10 articles
3. Test two extreme configurations:
   - **Configuration A (Optimistic)**: Optimistic=100, Educational=0, Urgent=0, Controversial=0
   - **Configuration B (Urgent)**: Optimistic=0, Educational=0, Urgent=100, Controversial=0

### Data Collection
For each configuration, record:
- Top 5 article titles
- Their weighted scores
- Their individual value scores
- Rank changes between configurations

### Expected Outcomes
- **Config A** should surface: innovations, solutions, positive developments
- **Config B** should surface: warnings, crises, urgent calls to action
- Same articles should rank in completely different positions

### Results Template

#### Configuration A Results (Optimistic=100)
| Rank | Title | Source | Weighted Score | Optimistic | Educational | Urgent | Controversial |
|------|-------|--------|----------------|------------|-------------|--------|---------------|
| 1 | [TITLE] | [SOURCE] | [SCORE] | [%] | [%] | [%] | [%] |
| 2 | ... | ... | ... | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... | ... | ... | ... |
| 4 | ... | ... | ... | ... | ... | ... | ... |
| 5 | ... | ... | ... | ... | ... | ... | ... |

#### Configuration B Results (Urgent=100)
| Rank | Title | Source | Weighted Score | Optimistic | Educational | Urgent | Controversial |
|------|-------|--------|----------------|------------|-------------|--------|---------------|
| 1 | [TITLE] | [SOURCE] | [SCORE] | [%] | [%] | [%] | [%] |
| 2 | ... | ... | ... | ... | ... | ... | ... |
| 3 | ... | ... | ... | ... | ... | ... | ... |
| 4 | ... | ... | ... | ... | ... | ... | ... |
| 5 | ... | ... | ... | ... | ... | ... | ... |

#### Rank Changes Analysis
Track how specific articles move between configurations:
- Article "X" was rank #1 in Config A but rank #15 in Config B
- Article "Y" was rank #10 in Config A but rank #2 in Config B

---

## Experiment 2: The "Clickbait Filter" Test

### Objective
Show how prioritizing "Educational" value filters out sensationalist content.

### Protocol
1. Search topic: **"Technology"** or **"Politics"**
2. Configuration: Educational=100, all others=0
3. Compare with baseline: All sliders=50

### Data Collection
- Identify headlines with clickbait patterns ("You won't believe...", "SHOCKING", etc.)
- Record their ranks under Educational=100 vs baseline
- Note which articles rise to the top

### Expected Outcomes
- Sensationalist headlines drop in ranking
- Explainers, deep-dives, educational content rises
- Demonstrates value-sensitive filtering in action

### Results Template

| Article Title | Baseline Rank | Educational=100 Rank | Change | Article Type |
|---------------|---------------|----------------------|--------|--------------|
| [Clickbait headline] | [RANK] | [RANK] | ↓ [N] | Sensationalist |
| [Educational article] | [RANK] | [RANK] | ↑ [N] | Explainer |
| ... | ... | ... | ... | ... |

---

## Experiment 3: Cross-Topic Consistency Test

### Objective
Verify that value scoring is consistent across different topics.

### Protocol
1. Apply same configuration to 3 different topics:
   - "Climate Change"
   - "Artificial Intelligence"  
   - "Healthcare"
2. Configuration: Optimistic=80, Educational=60, Urgent=20, Controversial=20

### Data Collection
- Top article from each topic
- Their value score distributions
- Check if "Optimistic" consistently scores high when selected

### Expected Outcomes
- Value labels should be semantically meaningful across topics
- Similar-style articles should score similarly regardless of topic

---

## Screenshots Required

### For Report Figures

1. **Figure 1a**: Climate Change results with Optimistic=100
   - Full screenshot showing top 3-5 articles with value breakdowns
   - Annotate key articles that are solution-focused

2. **Figure 1b**: Climate Change results with Urgent=100
   - Same view, different rankings
   - Annotate articles about crises/warnings

3. **Figure 2**: Side-by-side comparison
   - Split screen or composite showing how one article's position changes

4. **Figure 3**: Value breakdown visualization
   - Close-up of the horizontal bar charts showing value scores
   - Demonstrates transparency of the system

5. **Figure 4**: Educational filter in action
   - Before/after showing clickbait dropping

### Screenshot Naming Convention
- `experiment1_optimistic_top5.png`
- `experiment1_urgent_top5.png`
- `experiment2_educational_filter.png`
- `experiment3_topic_consistency.png`

---

## Key Insights for Discussion Section

### Connection to Course Themes

1. **Data-Centric AI (Mazumder et al.)**
   - Same dataset, different "goodness" definition
   - Traditional: good = engagement
   - Our system: good = value-alignment
   - Implication: Performance metrics must include human values

2. **Human-Centered AI (Shneiderman)**
   - Our system = High Control + High Automation
   - User has explicit control over ranking weights
   - AI handles complex semantic scoring
   - Trade-off: More control = more cognitive load

3. **Training Data Influence (Hammoudeh & Lowd)**
   - BART model's definition of "Optimistic" comes from its training data
   - This is a hidden form of designer control
   - Even with user control, upstream biases persist
   - Data cascade: Training data → Model → Rankings → User experience

4. **Value-Sensitive Design (Zhu et al.)**
   - We embedded value elicitation into the interface (sliders)
   - But: Value labels are Western-centric
   - But: Assumes users can articulate their values
   - Future: Participatory design with diverse stakeholders

---

## Limitations Observed

1. **Model Interpretation**: 
   - BART sometimes scores "urgent" high for renewable energy breakthroughs
   - Shows model's associations may not match human intuition

2. **Value Interdependence**:
   - Some articles score high on multiple values
   - Hard to isolate pure effects

3. **Topic Dependency**:
   - Some topics naturally skew toward certain values
   - "Climate Change" is inherently more "Urgent" than "Optimistic"

4. **Baseline Comparison**:
   - No control group of "engagement-optimized" ranking
   - Future work: A/B test against click-optimized system

---

## Data Appendix

All raw experimental data will be exported as CSV files:
- `experiment1_climate_optimistic.csv`
- `experiment1_climate_urgent.csv`
- `experiment2_tech_educational.csv`
- `experiment3_cross_topic.csv`

These will be included in the project submission ZIP.

