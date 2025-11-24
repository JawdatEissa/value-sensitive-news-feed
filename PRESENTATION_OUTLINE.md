# Presentation Outline - Value-Sensitive News Feed

**Target Length:** 1-2 minutes (or 5-10 minutes for extended)  
**Format:** Live demo + slides (optional)

---

## Slide 1: Title + Visual Abstract (10 seconds)

**Content:**
- **Title:** "Beyond Engagement: Value-Sensitive News Ranking"
- **Your Name(s)**
- **Visual:** System architecture diagram

**What to Say:**
> "I built a news ranking system that prioritizes user values instead of clicks. Let me show you how it works."

---

## Slide 2: The Problem (20 seconds)

**Visual:** Screenshot of typical clickbait headlines

**What to Say:**
> "Traditional news algorithms optimize for engagement—clicks and time-on-page. This leads to sensationalist headlines, doom-scrolling, and anxiety. The algorithm decides what's 'good,' not you."

**Key Point:** Users have no control over ranking criteria.

---

## Slide 3: Our Solution (20 seconds)

**Visual:** Screenshot of your app with sliders visible

**What to Say:**
> "What if YOU could define what makes news valuable? My system lets you adjust sliders for values like Optimism, Education, Urgency, and Controversy. Articles re-rank in real-time based on YOUR priorities."

**Key Point:** User control + AI automation = Human-Centered AI.

---

## Slide 4: Live Demo / Video (30-40 seconds)

**Option A: Live Demo**
1. Show app with "Climate Change" search results
2. Set Optimistic = 100, others = 0
3. Point out: "See, articles about solutions and innovation rise to the top"
4. Change to Urgent = 100
5. Point out: "Now articles about crises and warnings rank highest"

**Option B: Pre-recorded Video** (if live demo risky)
- Show same sequence
- Add voiceover or captions

**What to Say:**
> "Same articles, same data, completely different rankings. The algorithm serves YOUR values, not advertisers' goals."

---

## Slide 5: The "Twist" - Technical Architecture (15 seconds)

**Visual:** Flowchart showing:
```
NewsAPI → BART Model → Value Scores → User Sliders → Weighted Ranking
```

**What to Say:**
> "Under the hood, I use Facebook's BART model for zero-shot classification. It scores each article on all four values ONCE. When you move a slider, it's just fast math—no AI re-computation. That's why it's instant."

**Key Point:** Design choice enables real-time responsiveness.

---

## Slide 6: Key Findings (20 seconds)

**Visual:** Table showing rank changes from experiments

**What to Say:**
> "In my experiments, the same climate article ranked #1 when I prioritized Optimism but #15 when I prioritized Urgency. This proves that 'good data' isn't absolute—it depends on your values."

**Key Point:** Data-centric AI insight.

---

## Slide 7: Connection to Course Themes (20 seconds)

**Visual:** Bullet points with citations

**What to Say:**
> "This project operationalizes Shneiderman's Human-Centered AI by combining high automation with high user control. It implements Zhu et al.'s Value-Sensitive Design by embedding ethics directly into the algorithm. And it demonstrates Mazumder's data-centric principle: performance is relative to values."

**Key Point:** Deep engagement with course material.

---

## Slide 8: Critical Reflection - Limitations (15 seconds)

**Visual:** List of limitations

**What to Say:**
> "But there's a hidden catch: even though users control RANKING, I still control SEMANTICS. The AI's definition of 'Optimistic' comes from its training data, which is Western-centric. So designer control persists, hidden inside the model."

**Key Point:** Honest acknowledgment of limitations = academic rigor.

---

## Slide 9: Future Work & Takeaway (10 seconds)

**Visual:** Bullet points

**What to Say:**
> "Future work includes participatory design with diverse communities, transparency tools to explain AI scores, and longitudinal studies of how this affects user well-being."

**Takeaway:**
> "The big idea: if we want human-centered AI, we need to let humans define what 'good' means—not just optimize for engagement."

---

## Alternative: Demo-Only Format (1-2 minutes)

If you prefer to skip slides and just demo:

### Structure:

1. **Open app** (5 sec)
   - "This is my value-sensitive news feed"

2. **Explain sliders** (10 sec)
   - "These sliders let you control what values matter to you"

3. **Search topic** (5 sec)
   - "Let's search 'Climate Change'"

4. **Show initial results** (10 sec)
   - "Here are 10 articles, scored by AI on four values"

5. **Adjust Optimistic slider** (15 sec)
   - "Watch what happens when I prioritize optimism..."
   - "Articles about solutions rise to the top"

6. **Adjust Urgent slider** (15 sec)
   - "Now if I prioritize urgency..."
   - "Disaster and warning articles jump up"

7. **Show value breakdown** (15 sec)
   - "Each article shows WHY it ranked here—full transparency"
   - Point to bar charts

8. **Key insight** (20 sec)
   - "Same data, different values, different outcomes"
   - "This is human-centered AI: you control the goals, AI does the work"

9. **Limitation** (10 sec)
   - "But the AI's definition of 'optimistic' comes from training data"
   - "Designer control is hidden in the model"

10. **Conclusion** (5 sec)
    - "Thank you! Questions?"

**Total:** ~2 minutes

---

## Q&A Preparation

### Expected Questions & Answers:

**Q: "How accurate is the AI at detecting optimism?"**
> A: "BART achieves ~80-90% accuracy on semantic tasks, but 'optimism' is subjective. The model's definition comes from its training data, which may not match everyone's intuition. That's actually a key limitation I discuss in my report."

**Q: "Could users just set Controversial=0 and create an echo chamber?"**
> A: "Absolutely! That's a real tension. I've given users control, but they might use it to filter out perspectives they disagree with. This is a challenge for any personalization system—we've shifted the responsibility from designers to users, but that doesn't solve all problems."

**Q: "Why not just let users upvote/downvote articles?"**
> A: "That's the traditional approach—implicit feedback. But research shows that implicit signals (clicks) often reflect curiosity or impulse, not values. Explicit control (sliders) forces users to think about what they actually want, not just what catches their eye."

**Q: "What if users don't know what values they want?"**
> A: "Great question! That's a real usability challenge. In future work, I'd include preset profiles like 'Morning Motivation' or 'Deep Learning' for users who don't want fine-grained control. Shneiderman's framework includes low-control options too."

**Q: "How long does scoring take?"**
> A: "About 1-2 seconds per article on CPU, so 10-20 seconds for 10 articles. But scoring happens ONCE when you fetch news. Moving the sliders is instant—just math, no AI."

**Q: "Could this scale to thousands of articles?"**
> A: "With GPUs and batch processing, yes. BART can handle ~50 articles/second on GPU. For large-scale deployment, I'd pre-compute scores for all articles in advance, then just look them up when users search."

**Q: "What about non-English news?"**
> A: "Current limitation—BART is English-only. Multilingual models like XLM-R could extend this, but each language has different cultural associations with 'optimism,' so value labels would need localization."

---

## Presentation Tips

### Do's:
- ✅ Practice the demo 2-3 times
- ✅ Have backup screenshots if demo fails
- ✅ Speak slowly and clearly
- ✅ Make eye contact with audience
- ✅ Show enthusiasm—this is cool!
- ✅ Acknowledge limitations honestly

### Don'ts:
- ❌ Don't read slides word-for-word
- ❌ Don't assume audience knows technical details
- ❌ Don't oversell—be honest about what it can/can't do
- ❌ Don't go over time limit
- ❌ Don't panic if demo glitches—use mock data mode

---

## Technical Setup for Presentation

### Before You Present:

1. **Open the app in advance**
   ```bash
   streamlit run app.py
   ```
   - Wait for model to load
   - Test that sliders work
   - Have it ready in browser tab

2. **Prepare backup materials**
   - Screenshots of key moments
   - CSV data in case demo fails
   - Presentation mode (F11 for fullscreen)

3. **Test video/audio if remote**
   - Screen sharing works?
   - Can they see the app clearly?
   - Audio clear?

4. **Have mock data ready**
   - Don't rely on live API during presentation
   - Mock mode is safer and faster

---

## Extended Presentation (5-10 minutes)

If you have more time:

### Additional Slides:

**Slide 10: Related Work (2 min)**
- Traditional news recommenders (collaborative filtering)
- Zhu et al.'s value-sensitive design methodology
- Shneiderman's HCAI framework diagram
- How your work builds on theirs

**Slide 11: Implementation Details (2 min)**
- Architecture diagram (detailed)
- Code snippet showing scoring formula
- Performance optimization (score once, rank fast)
- Tech stack (Streamlit, HuggingFace, NewsAPI)

**Slide 12: Experimental Design (2 min)**
- Mood Swing Test protocol
- Clickbait Filter Test protocol
- Data tables with results
- Statistical significance (if applicable)

**Slide 13: Broader Impacts (1 min)**
- Implications for news industry
- User agency and information literacy
- Democratic discourse and filter bubbles
- Ethical considerations

---

## Elevator Pitch (30 seconds)

**If someone asks "What's your project about?"**

> "I built a news ranking app that lets users control what values matter—like optimism, education, or urgency—instead of optimizing for clicks. Using AI, it scores articles on these values, then users adjust sliders to re-rank results in real-time. Same data, different priorities, completely different outcomes. It's a practical demonstration of human-centered AI: users control the goals, AI does the work."

---

## One-Sentence Summary

**For quick references:**

> "A value-sensitive news ranking system that prioritizes user-defined values (optimism, education, urgency) over engagement metrics, demonstrating data-centric and human-centered AI principles."

---

**Remember:** Your project is strong. Demo the "Mood Swing" effect, acknowledge limitations, and connect to course themes. You've got this! 🚀

