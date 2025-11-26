# Visual Abstract Creation Prompt (v2)

**Purpose:** Detailed specifications for creating a Visual Abstract that scores 2/2 on the rubric.

---

## Rubric Requirements (What We Must Hit)

| Requirement                     | How We Address It                                             |
| ------------------------------- | ------------------------------------------------------------- |
| "Clear concise visual"          | Clean 3-layer architecture with formula shown                 |
| "Explains what project does"    | Shows Data → Classification Example → Weighting → Ranked Feed |
| "Explains motivation"           | Contrast "Engagement Feed" vs "Value-Sensitive Feed"          |
| "Feedback loop or architecture" | User weights → scoring formula → re-ranking                   |
| "Centerpiece for presentation"  | Bold, readable, shows the math clearly                        |

---

## DETAILED LAYOUT SPECIFICATION

### Full Visual Abstract Layout

```
┌─────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                                                                                  │
│                              VALUE-SENSITIVE NEWS RANKING                                        │
│                   "From Engagement Optimization to User-Defined Values"                          │
│                                                                                                  │
├─────────────────────────────────────────────────────────────────────────────────────────────────┤
│                                                                                                  │
│                                                                                                  │
│  ┌─────────────────┐            ┌────────────────────────────────┐            ┌───────────────────┐
│  │                 │            │                                │            │                   │
│  │   DATA LAYER    │            │      INTELLIGENCE LAYER        │            │  INTERFACE LAYER  │
│  │                 │            │                                │            │                   │
│  │   [API Icon]    │            │   BART Zero-Shot Classification│            │   User Weights    │
│  │                 │            │                                │            │                   │
│  │  NewsAPI.org    │            │   Example Article:             │            │  Optimistic ──●── │
│  │                 │  ────────► │   "Scientists discover cure"   │            │     w₁ = 0.8      │
│  │  250 Articles   │            │                                │            │                   │
│  │  8 Topics       │            │   ┌─────────────────────────┐  │            │  Educational ──●─ │
│  │                 │            │   │ "Is this Optimistic?"   │  │            │     w₂ = 0.6      │
│  │  • Technology   │            │   │    → Score: 0.85        │  │            │                   │
│  │  • Politics     │            │   │                         │  │            │  Urgent ─●─────── │
│  │  • Health       │            │   │ "Is this Educational?"  │  │            │     w₃ = 0.2      │
│  │  • Climate      │            │   │    → Score: 0.72        │  │            │                   │
│  │  • Economy      │            │   │                         │  │            │  Controversial ●─ │
│  │  • Science      │            │   │ "Is this Urgent?"       │  │            │     w₄ = 0.1      │
│  │  • Education    │            │   │    → Score: 0.45        │  │            │                   │
│  │  • Sports       │            │   │                         │  │  ────────► └─────────┬─────────┘
│  │                 │            │   │ "Is this Controversial?"│  │                      │
│  └─────────────────┘            │   │    → Score: 0.30        │  │                      │
│                                 │   └─────────────────────────┘  │                      │
│                                 │                                │                      │
│                                 │   Output: [0.85, 0.72, 0.45, 0.30]                    │
│                                 │              s₁    s₂    s₃    s₄                    │
│                                 └────────────────────┬───────────┘                      │
│                                                      │                                  │
│                                                      │                                  │
│                                                      ▼                                  │
│                                                                                         │
│                      ┌──────────────────────────────────────────────────────┐           │
│                      │                                                      │           │
│                      │                  SCORING FORMULA                     │           │
│                      │                                                      │◄──────────┘
│                      │   Final Score = (s₁×w₁ + s₂×w₂ + s₃×w₃ + s₄×w₄)      │
│                      │                 ─────────────────────────────────    │
│                      │                        w₁ + w₂ + w₃ + w₄             │
│                      │                                                      │
│                      │   = (0.85×0.8 + 0.72×0.6 + 0.45×0.2 + 0.30×0.1)      │
│                      │     ─────────────────────────────────────────────    │
│                      │                  0.8 + 0.6 + 0.2 + 0.1               │
│                      │                                                      │
│                      │   = 1.23 / 1.7 = 0.72 (72%)                          │
│                      │                                                      │
│                      └──────────────────────────────────────────────────────┘
│                                                      │
│                                                      │
│                                                      ▼
│                                                                                         
│                      ┌──────────────────────────────────────────────────────┐
│                      │                                                      │
│                      │                 RANKED NEWS FEED                     │
│                      │                                                      │
│                      │   1. "Scientists discover cure..."         (72%)     │
│                      │   2. "New education policy..."             (68%)     │
│                      │   3. "Climate summit results..."           (54%)     │
│                      │   4. "Political debate heats up..."        (31%)     │
│                      │                                                      │
│                      └──────────────────────────────────────────────────────┘
│                                                                                                  │
│                                                                                                  │
└─────────────────────────────────────────────────────────────────────────────────────────────────┘
```

---

## SECTION-BY-SECTION SPECIFICATIONS

### 1. DATA LAYER (Left)

**Purpose:** Show data source

**Content:**

- NewsAPI.org logo or API icon
- "250 Real Articles"
- "8 Topics" with bullet list:
  - Technology, Politics, Health, Climate
  - Economy, Science, Education, Sports

**Color:** Blue (#2196F3)

---

### 2. INTELLIGENCE LAYER (Center)

**Purpose:** Show HOW zero-shot classification works

**Content:**

**Header:** "BART Zero-Shot Classification"

**Example Box:**

```
Example Article: "Scientists discover cure for rare disease"

┌─────────────────────────────────────┐
│  Hypothesis Testing:                │
│                                     │
│  "Is this Optimistic?"    → 0.85    │
│  "Is this Educational?"   → 0.72    │
│  "Is this Urgent?"        → 0.45    │
│  "Is this Controversial?" → 0.30    │
└─────────────────────────────────────┘

Output Scores: [s₁, s₂, s₃, s₄]
               [0.85, 0.72, 0.45, 0.30]
```

**Color:** Purple (#9C27B0)

---

### 3. INTERFACE LAYER (Right)

**Purpose:** Show user controls with clear weight values

**Content:**

**Header:** "User Weights"

```
Optimistic     ──────────●──  w₁ = 0.8
Educational    ────────●────  w₂ = 0.6
Urgent         ──●──────────  w₃ = 0.2
Controversial  ●────────────  w₄ = 0.1
```

**Key elements:**

- 4 horizontal slider bars
- Slider position shows weight value
- Weight label (w₁, w₂, etc.) next to each
- Numeric value shown (0.8, 0.6, etc.)

**Color:** Green (#4CAF50)

---

### 4. SCORING FORMULA (Center-Bottom)

**Purpose:** Show the math clearly

**Content:**

```
                    SCORING FORMULA

    Final Score = (s₁ × w₁) + (s₂ × w₂) + (s₃ × w₃) + (s₄ × w₄)
                  ─────────────────────────────────────────────
                           w₁ + w₂ + w₃ + w₄

    Example:
    = (0.85 × 0.8) + (0.72 × 0.6) + (0.45 × 0.2) + (0.30 × 0.1)
      ─────────────────────────────────────────────────────────
                      0.8 + 0.6 + 0.2 + 0.1

    = 0.68 + 0.43 + 0.09 + 0.03
      ─────────────────────────
              1.7

    = 1.23 / 1.7 = 0.72 (72%)
```

**Color:** Orange border (#FF9800)

---

### 5. RANKED FEED (Bottom)

**Purpose:** Show the output

**Content:**

```
RANKED NEWS FEED (by Final Score)

1. "Scientists discover cure..."       72%
2. "New education policy..."           68%
3. "Climate summit results..."         54%
4. "Political debate heats up..."      31%
```

---

## AI IMAGE GENERATOR PROMPT

```
Create a professional academic infographic showing a news ranking system architecture.

LAYOUT: Vertical flow with 3 main sections across the top, formula in middle, output at bottom.

TOP ROW (3 boxes side by side):

BOX 1 - DATA LAYER (Blue #2196F3):
- Cloud/API icon
- Text: "NewsAPI.org"
- "250 Articles, 8 Topics"
- Arrow pointing right

BOX 2 - INTELLIGENCE LAYER (Purple #9C27B0):
- Brain icon
- Text: "BART Zero-Shot Classification"
- Show example: Article text with 4 questions
- "Is this Optimistic?" → 0.85
- "Is this Educational?" → 0.72
- "Is this Urgent?" → 0.45
- "Is this Controversial?" → 0.30
- Output: [0.85, 0.72, 0.45, 0.30]
- Arrow pointing right

BOX 3 - INTERFACE LAYER (Green #4CAF50):
- Slider icon
- Text: "User Weights"
- 4 horizontal sliders with labels:
  - Optimistic: w₁ = 0.8 (slider mostly right)
  - Educational: w₂ = 0.6 (slider center-right)
  - Urgent: w₃ = 0.2 (slider mostly left)
  - Controversial: w₄ = 0.1 (slider far left)
- Arrow pointing down

MIDDLE ROW - SCORING FORMULA (Orange border #FF9800):
- Large box showing the weighted average formula
- Formula: (s₁×w₁ + s₂×w₂ + s₃×w₃ + s₄×w₄) / (w₁+w₂+w₃+w₄)
- Show example calculation = 72%
- Arrows from both Intelligence and Interface layers pointing into this box

BOTTOM ROW - OUTPUT (Gray #757575):
- Text: "Ranked News Feed"
- List of 4 articles with percentage scores, sorted by score
- 1. Article A (72%)
- 2. Article B (68%)
- 3. Article C (54%)
- 4. Article D (31%)

Style: Clean academic poster, white background, generous spacing between elements, minimal text, clear arrows showing flow. NO footer or legend needed.
Title at top: "Value-Sensitive News Ranking"
```

---

## SIMPLIFIED VERSION (If space is limited)

```
┌──────────────────────────────────────────────────────────────────────────────┐
│                                                                               │
│                        VALUE-SENSITIVE NEWS RANKING                           │
│                                                                               │
├──────────────────────────────────────────────────────────────────────────────┤
│                                                                               │
│                                                                               │
│   DATA                    BART CLASSIFICATION              USER WEIGHTS      │
│   ────                    ──────────────────               ────────────      │
│                                                                               │
│   250                     "Is this [VALUE]?"               Optimistic: 0.8   │
│   Articles      →         → Optimistic: 0.85        →      Educational: 0.6  │
│   8 Topics                → Educational: 0.72              Urgent: 0.2       │
│                           → Urgent: 0.45                   Controversial: 0.1│
│                           → Controversial: 0.30                              │
│                                                                  │           │
│                                                                  ▼           │
│                                                                               │
│                      ┌────────────────────────────────────┐                  │
│                      │                                    │                  │
│                      │   Score = Σ(sᵢ × wᵢ) / Σ(wᵢ)      │                  │
│                      │        = 72% → RANK #1             │                  │
│                      │                                    │                  │
│                      └────────────────────────────────────┘                  │
│                                                                               │
│                                                                               │
└──────────────────────────────────────────────────────────────────────────────┘
```

---

## CANVA/FIGMA STEP-BY-STEP

1. **Canvas:** 1920 × 1080 px (16:9 presentation slide)

2. **Title Bar:**

   - "Value-Sensitive News Ranking" (36pt, bold)
   - Subtitle: "From Engagement to User Values" (18pt, italic)

3. **Three Top Boxes (equal width):**

   - Blue box: DATA LAYER
   - Purple box: INTELLIGENCE LAYER
   - Green box: INTERFACE LAYER

4. **Intelligence Layer Detail:**

   - Add text box: "Example: 'Scientists discover cure...'"
   - Add 4 lines showing hypothesis testing:
     - "Optimistic? → 0.85"
     - "Educational? → 0.72"
     - "Urgent? → 0.45"
     - "Controversial? → 0.30"

5. **Interface Layer Detail:**

   - Add 4 slider graphics (rectangles with circle handles)
   - Position handles to show different weights
   - Label each: "w₁ = 0.8", "w₂ = 0.6", etc.

6. **Formula Box (center, below top row):**

   - Orange border
   - Show formula with actual numbers
   - Result: "= 72%"

7. **Output Box (bottom):**

   - "Ranked Feed" header
   - 4 article placeholders with scores

8. **Arrows:**
   - Add curved arrows connecting layers
   - Data → Intelligence → Interface → Formula → Output

---

## VALIDATION CHECKLIST

Before submitting, verify:

- [ ] Can you see HOW classification works? (hypothesis testing)
- [ ] Are the 4 scores (s₁, s₂, s₃, s₄) clearly shown?
- [ ] Are the 4 weights (w₁, w₂, w₃, w₄) clearly shown with sliders?
- [ ] Is the formula visible and understandable?
- [ ] Is there an example calculation?
- [ ] Does the output show ranked articles?
- [ ] Is the motivation clear (engagement vs values)?

---

## CAPTION (Use with figure)

> **Visual Abstract:** The Value-Sensitive News Ranking Pipeline. (1) The Data Layer fetches 250 articles from NewsAPI across 8 topics. (2) The Intelligence Layer uses BART zero-shot classification to score each article by asking "Is this [Optimistic/Educational/Urgent/Controversial]?" and recording entailment probabilities. (3) The Interface Layer allows users to set weight values (w₁–w₄) via sliders. (4) The Scoring Formula computes a weighted average: Σ(score × weight) / Σ(weights), producing a final percentage that determines article ranking. Unlike engagement-optimized feeds that concentrate 65% on controversial content, our system allows 176-position ranking swings based on user values.

---

_Prompt v2 created: November 25, 2024_  
_For CMPT419 Visual Abstract (2 points)_
