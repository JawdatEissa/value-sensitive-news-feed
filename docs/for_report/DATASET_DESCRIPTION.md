# Dataset Description

**Purpose:** Describes the 250-article dataset used for all analysis in this project.  
**For:** Gemini AI report writing assistance.

---

## Source and Collection

The analysis dataset consists of **250 real news articles** fetched from **NewsAPI.org** on November 24, 2024. Articles were collected using stratified sampling across 8 news categories to ensure topic diversity. We queried NewsAPI for each topic separately, retrieving between 20-50 articles per category based on availability.

---

## Topic Distribution

| Topic            | Articles | Percentage |
| ---------------- | -------- | ---------- |
| Technology       | 50       | 20%        |
| Politics         | 40       | 16%        |
| Health           | 35       | 14%        |
| Climate Change   | 30       | 12%        |
| Economy/Business | 30       | 12%        |
| Science Research | 25       | 10%        |
| Education        | 20       | 8%         |
| Sports           | 20       | 8%         |

---

## Article Structure

Each article contains:

- **Title:** The headline of the article
- **Description:** A 1-2 sentence summary/preview
- **Source:** The news outlet (e.g., BBC, CNN, TechCrunch)
- **URL:** Link to the original article
- **Published Date:** When the article was published
- **Topic Query:** The category used to fetch the article

---

## AI Scoring Process

Each article was scored using the **facebook/bart-large-mnli** zero-shot classification model. The model analyzed the combined title + description text and assigned probability scores (0-100%) for how well the article matches each of four value dimensions:

| Value Dimension   | What It Measures                                  |
| ----------------- | ------------------------------------------------- |
| **Optimistic**    | Positive, hopeful, solution-focused content       |
| **Educational**   | Informative, teaches something, explains concepts |
| **Urgent**        | Time-sensitive, breaking news, crisis-related     |
| **Controversial** | Debate-provoking, polarizing, conflict-focused    |

---

## Score Statistics (Raw BART Scores)

| Dimension     | Mean  | Min   | Max   | Std Dev |
| ------------- | ----- | ----- | ----- | ------- |
| Optimistic    | 11.2% | 0.01% | 95.3% | 17.0%   |
| Educational   | 21.4% | 0.01% | 99.8% | 22.5%   |
| Urgent        | 76.5% | 5.0%  | 99.8% | 15.2%   |
| Controversial | 77.7% | 6.4%  | 99.9% | 17.8%   |

---

## Normalization

Raw BART scores were also normalized per-dimension using min-max scaling to create a 0-100 range for each dimension. This ensures all value dimensions have equal influence potential when calculating weighted user preferences.

**Formula:** `normalized_score = (raw_score - min) / (max - min) * 100`

---

## Key Dataset Characteristics

1. **Real-world data:** All articles are genuine news from major outlets, not synthetic
2. **Temporal snapshot:** Articles from a single 24-hour period, avoiding temporal bias
3. **Multi-topic coverage:** Spans hard news (politics, climate) and soft news (sports, entertainment)
4. **Inherent bias visible:** The dataset reflects real news patterns—urgency and controversy dominate (77-78% average), while optimism is rare (11% average)

---

## Data Files

| File                                    | Description                                     |
| --------------------------------------- | ----------------------------------------------- |
| `analysis/real_articles_dataset.json`   | Raw articles before scoring                     |
| `analysis/scored_articles_dataset.json` | Articles with BART scores and normalized scores |

---

## Quotable Statement for Report

> "We collected 250 real news articles from NewsAPI.org using stratified sampling across 8 news categories. Each article was scored using the BART zero-shot classification model across four value dimensions: Optimistic, Educational, Urgent, and Controversial. The dataset reveals inherent news media bias—urgency and controversy average 77%, while optimism averages only 11%."

---

_Document created: November 25, 2024_  
_For CMPT419 Project Report_
