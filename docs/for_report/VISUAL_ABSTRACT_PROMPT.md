# Visual Abstract Creation Prompt

**Purpose:** Detailed specifications for creating a Visual Abstract that scores 2/2 on the rubric.

---

## Rubric Requirements (What We Must Hit)

| Requirement | How We Address It |
|-------------|-------------------|
| "Clear concise visual" | Clean 3-layer architecture with minimal text |
| "Explains what project does" | Shows Data → AI Scoring → User Control → Ranked Feed |
| "Explains motivation" | Contrast "Engagement Feed" vs "Value-Sensitive Feed" |
| "Feedback loop or architecture" | User sliders → instant re-ranking loop |
| "Centerpiece for presentation" | Bold, readable, professional design |

---

## DETAILED PROMPT FOR DIAGRAM CREATION

### Option A: Use with AI Image Generators (DALL-E, Midjourney)

```
Create a professional infographic-style system architecture diagram for an academic project.

LAYOUT: Horizontal flow, left to right, with 3 main sections:

SECTION 1 (LEFT) - "DATA LAYER":
- Icon: News/newspaper stack or API cloud
- Label: "250 Real News Articles"
- Subtitle: "8 Topics via NewsAPI"
- Color: Blue (#2196F3)

SECTION 2 (CENTER) - "INTELLIGENCE LAYER":
- Icon: Brain or neural network
- Label: "BART Zero-Shot Classification"
- Show 4 colored bars representing scores:
  - Green bar: "Optimistic 11%"
  - Blue bar: "Educational 21%"
  - Orange bar: "Urgent 77%"
  - Red bar: "Controversial 78%"
- Color: Purple (#9C27B0)

SECTION 3 (RIGHT) - "INTERFACE LAYER":
- Icon: Sliders/dashboard
- Label: "User Value Controls"
- Show 4 slider icons
- Arrow pointing to "Ranked News Feed"
- Color: Green (#4CAF50)

BOTTOM: Circular feedback arrow from "Ranked Feed" back to "User Controls" with label "Real-time Re-ranking"

TOP BANNER: Title "Value-Sensitive News Ranking" with subtitle "From Engagement to User Values"

CONTRAST BOX (optional): Small comparison showing:
- Left: "Traditional: Engagement-Optimized → 65% Controversial"
- Right: "Ours: Value-Sensitive → Balanced Feed"

Style: Clean, minimalist, academic poster style. White background. Sans-serif fonts. High contrast.
```

---

### Option B: Manual Creation (PowerPoint/Figma/Canva)

#### Layout Specifications

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    VALUE-SENSITIVE NEWS RANKING                              │
│         "From Engagement Optimization to User-Defined Values"                │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────────┐      ┌──────────────────┐      ┌──────────────────┐       │
│  │  DATA LAYER  │      │ INTELLIGENCE     │      │  INTERFACE       │       │
│  │              │      │    LAYER         │      │    LAYER         │       │
│  │  [API Icon]  │ ───► │  [Brain Icon]    │ ───► │  [Sliders]       │       │
│  │              │      │                  │      │                  │       │
│  │  250 Real    │      │  BART Model      │      │  User Controls   │       │
│  │  Articles    │      │  Scores Each     │      │  Weight Values   │       │
│  │              │      │  Article on      │      │                  │       │
│  │  8 Topics    │      │  4 Dimensions    │      │  ○ Optimistic    │       │
│  │  • Tech      │      │                  │      │  ○ Educational   │       │
│  │  • Politics  │      │  ┌────────────┐  │      │  ○ Urgent        │       │
│  │  • Health    │      │  │Opt:  11%   │  │      │  ○ Controversial │       │
│  │  • Climate   │      │  │Edu:  21%   │  │      │                  │       │
│  │  • Economy   │      │  │Urg:  77%   │  │      └────────┬─────────┘       │
│  │  • Science   │      │  │Con:  78%   │  │               │                 │
│  │  • Education │      │  └────────────┘  │               │                 │
│  │  • Sports    │      │                  │               ▼                 │
│  └──────────────┘      └──────────────────┘      ┌──────────────────┐       │
│         │                                         │  RANKED FEED     │       │
│         │                                         │  [Article List]  │       │
│         │                                         │  1. Article A    │       │
│         │              ◄─────────────────────────│  2. Article B    │       │
│         │              Real-time Re-ranking       │  3. Article C    │       │
│         │              Feedback Loop              └──────────────────┘       │
│                                                                              │
├─────────────────────────────────────────────────────────────────────────────┤
│  KEY INSIGHT                                                                 │
│  ┌─────────────────────────────┐    ┌─────────────────────────────┐         │
│  │  ENGAGEMENT FEED            │    │  VALUE-SENSITIVE FEED       │         │
│  │  65% Controversial          │ vs │  User-Defined Balance       │         │
│  │  Articles buried by clicks  │    │  176-position ranking swings│         │
│  └─────────────────────────────┘    └─────────────────────────────┘         │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

### Color Palette

| Element | Color | Hex Code |
|---------|-------|----------|
| Data Layer | Blue | #2196F3 |
| Intelligence Layer | Purple | #9C27B0 |
| Interface Layer | Green | #4CAF50 |
| Optimistic | Light Green | #8BC34A |
| Educational | Blue | #03A9F4 |
| Urgent | Orange | #FF9800 |
| Controversial | Red | #F44336 |
| Background | White | #FFFFFF |
| Text | Dark Gray | #333333 |
| Arrows | Gray | #757575 |

---

### Key Elements to Include

#### MUST HAVE (for 2/2):
1. ✅ **Three-layer architecture** (Data → AI → User)
2. ✅ **The 4 value dimensions** with percentages
3. ✅ **User sliders** showing control
4. ✅ **Feedback loop arrow** (real-time re-ranking)
5. ✅ **Contrast** between engagement vs value-sensitive

#### NICE TO HAVE:
- Key statistics (176-position swing, 72% ghost data)
- Small icons for each layer
- Topic list in Data Layer

#### AVOID:
- ❌ Too much text
- ❌ Complex flowcharts
- ❌ Technical jargon
- ❌ More than 3 colors per layer

---

### Caption (Use with figure)

**Short version:**
> "The Value-Sensitive News Ranking Pipeline. Articles are fetched from NewsAPI, scored by BART on 4 value dimensions, and re-ranked in real-time based on user slider inputs."

**Long version:**
> "Visual Abstract: Our system implements Value-Sensitive Design in news aggregation. The Data Layer collects 250 articles via stratified sampling. The Intelligence Layer uses BART zero-shot classification to score each article on Optimistic (11%), Educational (21%), Urgent (77%), and Controversial (78%) dimensions—revealing inherent news bias. The Interface Layer allows users to set value weights via sliders, triggering real-time re-ranking. Unlike engagement-optimized feeds (65% controversial), our system enables user-defined information diets with ranking swings of up to 176 positions."

---

### Tools Recommended

| Tool | Best For | Difficulty |
|------|----------|------------|
| **Canva** | Quick, professional templates | Easy |
| **Figma** | Precise control, collaboration | Medium |
| **PowerPoint** | Already familiar, exportable | Easy |
| **draw.io** | Free, flowchart-focused | Easy |
| **Lucidchart** | Professional diagrams | Medium |
| **DALL-E/Midjourney** | AI-generated (less control) | Easy |

---

### Example Prompt for Canva/Figma

```
1. Create a horizontal infographic (1920x1080 px)
2. Add title: "Value-Sensitive News Ranking"
3. Create 3 rounded rectangles side by side:
   - Blue box: "DATA LAYER" with newspaper icon
   - Purple box: "INTELLIGENCE LAYER" with brain icon
   - Green box: "INTERFACE LAYER" with slider icon
4. Add arrows between boxes (→)
5. Inside purple box, add 4 small horizontal bars with percentages
6. Below green box, add "RANKED FEED" output
7. Add curved arrow from output back to green box labeled "Real-time Feedback"
8. At bottom, add comparison box: "Engagement (65% Controversial) vs Values (User Choice)"
```

---

### Validation Checklist

Before submitting, verify:

- [ ] Can someone understand what the system does in 10 seconds?
- [ ] Is the motivation clear (engagement → values)?
- [ ] Are the 3 layers visually distinct?
- [ ] Is there a feedback loop shown?
- [ ] Are the 4 value dimensions visible?
- [ ] Is it readable from 6 feet away (presentation test)?
- [ ] Does it fit on one slide?

---

## FINAL TIP

> **The visual abstract should answer these questions at a glance:**
> 1. What goes IN? (News articles)
> 2. What does the AI DO? (Score on 4 values)
> 3. What does the USER control? (Sliders)
> 4. What comes OUT? (Personalized ranked feed)
> 5. WHY is this better? (Values > Engagement)

---

_Prompt created: November 25, 2024_  
_For CMPT419 Visual Abstract (2 points)_

