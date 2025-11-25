# Report Review & Feedback

**Document:** "Beyond Engagement: Implementing Value-Sensitive Design in News Aggregation Algorithms"  
**Reviewer:** AI Assistant  
**Date:** November 25, 2024

---

## Overall Assessment

**Grade Potential:** Strong B+ to A-  
**Main Strengths:** Clear structure, strong connection to course themes, original findings (Ghost Data, Mood Swing)  
**Main Weaknesses:** Some redundancy, missing figure references, a few logical gaps

---

## SECTION-BY-SECTION FEEDBACK

---

### 1. ABSTRACT ✅ Good

**Strengths:**
- Concise and impactful
- Highlights key findings (176-position swings, 72% ghost data)
- Uses course terminology ("Hidden Control," "Training Data Influence")

**Minor Edit:**
- "1,000+ user configurations" → Consider specifying "1,019" for precision

**No major changes needed.**

---

### 2. VISUAL ABSTRACT ⚠️ Needs Work

**Issues:**
1. **"Visual Abstract 1" is described but you call it a "System Architecture Diagram"** - Is this actually a visual abstract or a technical diagram? Clarify.
2. **The three-layer explanation is redundant** - You describe the pipeline in the caption AND again in bullet points. Choose one.

**Suggested Fix:**
```
Delete the bullet point explanation OR move it to Section 3.1 (System Architecture).
Keep only the caption here.
```

---

### 3. INTRODUCTION ✅ Good

**Strengths:**
- Clear research question
- Well-structured contributions (Technical, Empirical, Theoretical)

**Minor Issues:**
1. **"Week 2's Toward Practices for HCML (Chancellor)"** - The citation format is inconsistent. Sometimes you say "Week 2's [Paper]" and sometimes just "[Paper]." Pick one style.

**Suggested Edit:**
- Either use "Chancellor (2023)" consistently OR "Week 2: Chancellor" consistently throughout.

---

### 4. RELATED WORK ⚠️ Needs Polish

**Issues:**
1. **Too brief** - Each subsection is only 2-3 sentences. This feels rushed.
2. **Missing depth** - You cite papers but don't engage with their specific claims.

**Suggested Improvements:**
- For Shneiderman: Explain what "High Automation, High Control" means in 1-2 more sentences.
- For Data Cascades: Briefly explain what a cascade IS before claiming you examine one.

**Example Fix (Data Cascades section):**
```
BEFORE: "Drawing on Week 5's Training Data Influence..."
AFTER: "Data Cascades occur when upstream data decisions compound into downstream failures. 
Drawing on Sambasivan et al., we examine how..."
```

---

### 5. METHODS ⚠️ Some Redundancy

**5.1 System Architecture:**
- ❌ **REDUNDANT with Visual Abstract** - You describe the 4-stage pipeline here AND in the Visual Abstract. Choose one location.
- ✅ Good technical detail otherwise.

**5.2 Dataset:**
- ✅ Good. Clear and concise.
- Minor: Consider adding "Total: 250 articles" at the end of the percentage list.

**5.3 Scoring Engine:**
- ✅ Excellent explanation of zero-shot classification
- ✅ The "Example" box is very effective
- Minor: You mention "min-max scaling" but don't show the formula. Either add it or reference where it's explained.

**5.4 Ranking Interface:**
- ⚠️ **Formula formatting issue** - The LaTeX formula appears broken:
  ```
  Sarticle =Scorev  wv wv
  ```
  Should be:
  ```
  S_article = Σ(Score_v × w_v) / Σ(w_v)
  ```

---

### 6. RESULTS ⚠️ Strong but Needs Organization

**6.1 Micro-Dynamics:**
- ✅ Good finding (176-position swing)
- ⚠️ "Visual Abstract 2" - Why is a results figure called a "Visual Abstract"? This is confusing. Just call it "Figure X."

**6.2 Macro-Dynamics:**
- ✅ Clear finding (65% → 25% controversial)
- ⚠️ "Visual Abstract 3" - Same issue. Just use "Figure X."

**6.3 Ghost Data:**
- ✅ Excellent finding
- ✅ Good use of multiple figures (A1, A3)
- ⚠️ Missing Figure A2 (Score Profiles) and A4 (Hidden Gems) - These are strong figures. Consider adding them or mentioning why they're excluded.

**6.4 Semantic & Topic Bias:**
- ⚠️ **REDUNDANT with 6.3** - The topic bias finding (Politics=90% Controversial) overlaps with the Ghost Data topic analysis. Consider merging.

**6.5 Value Trade-offs:**
- ✅ Good empirical finding (r = -0.35)
- Minor: You say "confirms theoretical tension" but never stated the hypothesis earlier. Add a setup sentence.

---

### 7. DISCUSSION ✅ Strong

**Strengths:**
- Excellent connection to course readings
- Each subsection ties back to a specific week
- "Hidden Control" framing is compelling

**Issues:**
1. **5.5 Headline Distortion** - This feels tacked on. It's introduced suddenly without a figure reference. Either:
   - Add a figure for it, OR
   - Move it to Results section 6.X, OR
   - Delete it (if you don't have strong data)

2. **Minor repetition** - Some phrases repeat from Results (e.g., "72% ghost data" appears 3+ times total in the paper).

---

### 8. CONNECTION TO CLASS THEMES ⚠️ Redundant

**Issue:**
- This section largely **repeats the Discussion**. You already connected each finding to course themes in Section 5.

**Options:**
1. **Delete this section entirely** (Discussion already covers it)
2. **Convert to a table** for quick reference:

```markdown
| Week | Theme | Our Finding |
|------|-------|-------------|
| 2 | DataPerfs | 176-position swings prove "good" is value-dependent |
| 3 | HCAI | Sliders + BART = High Control + High Automation |
| 5 | Training Data | BART's 11% Optimism limits user agency |
```

---

### 9. ARTIFACT QUALITY ⚠️ Weak

**Issues:**
1. **Too brief** - Only one paragraph for the entire artifact description.
2. **No technical details** - You mention "modular code" but don't explain the architecture.
3. **"As a solo project"** - This sounds defensive. Remove or rephrase.

**Suggested Improvements:**
- Add: Lines of code, number of files, testing approach
- Add: Screenshot of the UI
- Add: Performance metrics (e.g., "Scores 20 articles in ~2 seconds")

---

### 10. REFERENCES ✅ Good

**Minor Issue:**
- Missing some citations that appear in the text (e.g., "Week 4's Value-Sensitive Algorithm Design (Zhu et al.)" is mentioned but the reference is incomplete).

---

## CRITICAL ISSUES TO FIX

| Priority | Issue | Location | Action |
|----------|-------|----------|--------|
| 🔴 HIGH | Formula is broken | Section 5.4 | Fix LaTeX formatting |
| 🔴 HIGH | "Visual Abstract" naming confusion | Sections 4.1, 4.2 | Rename to "Figure X" |
| 🟡 MEDIUM | Pipeline described twice | Visual Abstract + 5.1 | Delete one |
| 🟡 MEDIUM | Section 6 repeats Section 5 logic | Connection to Themes | Merge or delete |
| 🟡 MEDIUM | Missing figures A2, A4 | Section 6.3 | Add or explain omission |
| 🟢 LOW | Headline Distortion orphaned | Section 5.5 | Add figure or move |

---

## REDUNDANCY ANALYSIS

### Phrases that appear too often:

| Phrase | Count | Suggestion |
|--------|-------|------------|
| "72% of articles" / "Ghost Data" | 4+ times | Keep 2 max (Results + Discussion) |
| "176-position swing" | 3 times | Keep 2 max |
| "High Control, High Automation" | 3 times | Keep 2 max |
| Pipeline description | 2 full descriptions | Delete Visual Abstract version |

---

## MISSING ELEMENTS

1. **Limitations section** - Every good paper acknowledges limitations. Add:
   - "Our values are designer-imposed, not user-defined"
   - "250 articles may not generalize"
   - "Single temporal snapshot"

2. **Future Work** - Brief 2-3 sentences on what's next.

3. **Figure for Headline Distortion** - Either add fig7_headline_distortion.png or delete the mention.

4. **User Study** - You claim "meaningful control" but have no user feedback. Acknowledge this limitation.

---

## STRUCTURAL SUGGESTION

Consider this reorganization:

```
1. Abstract ✓
2. Introduction ✓
3. Related Work (expand slightly)
4. Methods ✓
5. Results (merge 6.3 and 6.4)
6. Discussion (absorb "Connection to Themes")
7. Limitations & Future Work (NEW)
8. Artifact Description (expand)
9. References ✓
```

---

## QUICK WINS (Easy fixes, high impact)

1. ✅ Fix the formula in 5.4
2. ✅ Rename "Visual Abstract 2/3" to "Figure 4/6"
3. ✅ Add a 3-sentence Limitations paragraph
4. ✅ Delete "Connection to Class Themes" section (or convert to table)
5. ✅ Remove "As a solo project" from Artifact section

---

## FINAL VERDICT

**Strengths:**
- Original findings (Ghost Data, Mood Swing) are publication-worthy
- Strong course connections
- Clear writing style

**Weaknesses:**
- Some structural redundancy
- Missing limitations acknowledgment
- Artifact section underdeveloped

**Estimated Grade:** B+ (current) → A- (with fixes above)

---

_Review completed: November 25, 2024_

