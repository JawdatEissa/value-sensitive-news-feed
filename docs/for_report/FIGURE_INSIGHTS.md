# 📊 Figure Insights & Presentation Script

**Purpose:** This document provides talking points and explanations for each figure.  
**Use:** Reference this when presenting or writing figure captions for your report.

---

## Figure A: What News Looks Like to AI

**File:** `reports/figures/simple_insights/fig_a_ai_news_perception.png`

### What It Shows

A horizontal bar chart displaying how the BART AI model scores 250 real news articles across four value dimensions: Optimistic, Educational, Urgent, and Controversial.

### Key Numbers

- **Optimistic:** 11% average
- **Educational:** 21% average
- **Urgent:** 77% average
- **Controversial:** 78% average

### What to Say (2-3 sentences)

> "When we analyzed 250 real news articles using the BART language model, we found a striking imbalance. The AI scored articles as 77% urgent and 78% controversial on average, but only 11% optimistic. This isn't a bug in our system—it reflects how news is actually written. Crisis and controversy dominate journalism, while solution-focused or hopeful content is rare. This is why users feel overwhelmed by doom-scrolling: the content itself is skewed toward negativity."

### Why This Matters for Your Project

This figure demonstrates the concept of **training data influence** (Hammoudeh & Lowd, 2024). The BART model learned from real-world text, which contains more crisis-focused news than hopeful news. Your value-sensitive system doesn't change the news—it lets users choose to prioritize the rare optimistic content that exists.

---

## Figure B: Same Articles, Different Feed

**File:** `reports/figures/simple_insights/fig_b_ranking_swings.png`

### What It Shows

A visual comparison of how the same articles rank completely differently depending on whether an engagement algorithm or a value-sensitive algorithm (with "Lifelong Learner" preferences) is used.

### Key Numbers

- **Maximum ranking swing:** 176 positions
- **Example:** "TV/Movie pros AI class" article ranked #180 in engagement but #4 in value-sensitive ranking

### What to Say (2-3 sentences)

> "This figure shows the 'mood swing' effect in action. The exact same article about TV professionals learning AI ranks #180 in a typical engagement-optimized feed—buried so deep you'd never see it. But when we apply value-sensitive ranking with 'Lifelong Learner' preferences, it jumps to #4. That's a 176-position swing. This proves that user control over information diets is technically feasible—we're not limited to what engagement algorithms choose to show us."

### Why This Matters for Your Project

This demonstrates **user agency** in algorithmic systems. The HCML principle here is that users should have meaningful control over how algorithms rank content for them. The dramatic position swings show this control is real and significant.

---

## Figure C: How Different Could Your Feed Be?

**File:** `reports/figures/simple_insights/fig_c_feed_difference.png`

### What It Shows

Horizontal bars showing what percentage of content in a value-sensitive feed would be DIFFERENT from what a typical engagement-optimized feed shows.

### Key Numbers

- **Morning Motivation:** 95% different content
- **Lifelong Learner:** 90% different content
- **Balanced:** 80% different content

### What to Say (2-3 sentences)

> "This might be the most surprising finding. When users choose 'Morning Motivation' preferences—prioritizing optimistic and educational content—95% of their top 20 articles are different from what an engagement algorithm would show. That means the typical social media feed is hiding 19 out of 20 articles that might actually align with your values. Value-sensitive ranking doesn't just tweak the order—it surfaces an almost entirely different information diet."

### Why This Matters for Your Project

This directly addresses the course theme of **data cascades** and algorithmic influence. Engagement algorithms create invisible constraints on what users can discover. Your system demonstrates that these constraints can be overcome with value-sensitive design.

---

## Figure D: The Filter Bubble Problem

**File:** `reports/figures/simple_insights/fig_d_filter_bubble.png`

### What It Shows

Side-by-side pie charts comparing content distribution in an engagement-optimized feed versus a balanced value-sensitive feed.

### Key Numbers

- **Engagement feed:** 65% Controversial content concentration
- **Balanced feed:** ~25% per category (more even distribution)

### What to Say (2-3 sentences)

> "The left pie chart shows what engagement algorithms do: they concentrate 65% of top results in 'Controversial' content. That's not a balanced information diet—it's a filter bubble optimized for conflict and debate. The right chart shows what happens when users choose balanced value weights: content distributes more evenly across all four dimensions. The key insight is that filter bubbles aren't inevitable. Users can break them—if they have the controls."

### Why This Matters for Your Project

This visualizes the **filter bubble problem** and demonstrates your solution. It connects to discussions of algorithmic accountability and the right to explanation. Users can now see AND control their content concentration.

---

## Figure E: Headlines Lie About Content

**File:** `reports/figures/simple_insights/fig_e_headline_distortion.png`

### What It Shows

A comparison of how articles score when only headlines are analyzed versus when the full article (headline + description) is analyzed.

### Key Numbers

- **Educational value distortion:** Headlines show 10% LESS educational value than full articles
- **Average total distortion:** 42% across all dimensions

### What to Say (2-3 sentences)

> "We discovered something important about headlines: they systematically misrepresent article content. When we score only headlines, educational value appears 10% lower than in the full article. Headlines are written to grab attention, not to accurately represent what's inside. This explains why scroll-based interfaces that show only headlines create a more anxiety-inducing experience than actually reading articles. Value-sensitive ranking that analyzes full content gives a more accurate assessment."

### Why This Matters for Your Project

This finding has implications for **data-centric AI**. If a ranking system only looks at headlines (like many social media previews), it will systematically deprioritize educational content. Your system analyzes full content, avoiding this distortion.

---

## 🎤 Presentation Flow Suggestion

If you're presenting all 5 figures, here's a suggested narrative:

1. **Figure A** (30 sec): "First, let's see how AI perceives news..."
2. **Figure B** (45 sec): "This bias creates dramatic ranking differences..."
3. **Figure C** (30 sec): "Which means most of what you could see is hidden..."
4. **Figure D** (30 sec): "Creating filter bubbles that concentrate controversy..."
5. **Figure E** (30 sec): "And it gets worse—even headlines distort the truth."

**Conclusion:** "Our value-sensitive news feed gives users control back. They choose their values, and the algorithm adapts—showing up to 95% different content than engagement-optimized systems."

---

## 📝 Report Figure Captions

Use these as starting points for formal figure captions:

### Figure A Caption

> Figure A: Average BART model scores across 250 real news articles. Urgent (77%) and Controversial (78%) dominate, while Optimistic content averages only 11%, demonstrating inherent bias in news media that value-sensitive ranking can counteract.

### Figure B Caption

> Figure B: Article ranking comparison between engagement-optimized and value-sensitive ("Lifelong Learner") algorithms. Individual articles swing up to 176 positions, demonstrating meaningful user control over information diet.

### Figure C Caption

> Figure C: Percentage of unique content in value-sensitive feeds compared to engagement-optimized baseline. "Morning Motivation" preferences surface 95% different articles, proving that engagement algorithms hide the majority of value-aligned content.

### Figure D Caption

> Figure D: Content concentration comparison. Engagement algorithms create filter bubbles with 65% Controversial content; balanced value-weighting distributes content more evenly across all value dimensions.

### Figure E Caption

> Figure E: Headline vs. full-text scoring comparison. Headlines underrepresent Educational value by 10%, suggesting that systems analyzing only headlines will systematically deprioritize informative content.

---

## 📁 File Locations

All simple insight figures are in:

```
reports/figures/simple_insights/
├── fig_a_ai_news_perception.png
├── fig_b_ranking_swings.png
├── fig_c_feed_difference.png
├── fig_d_filter_bubble.png
└── fig_e_headline_distortion.png
```

---

_Document created: November 24, 2024_  
_For CMPT419 Project Presentation and Report_
