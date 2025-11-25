# 📤 Documents to Send to Gemini for Report Writing Help

## 🎯 Essential Documents (Send These)

### 1. **PROJECT_SUMMARY_FOR_AI.md** ⭐ MOST IMPORTANT
**What it is:** Complete project overview designed for AI consumption  
**Why send it:** Gives Gemini full context about what you built, why, and how  
**Size:** ~10 pages  
**Contains:**
- Project overview and problem statement
- Technical architecture and implementation
- Connection to ALL course concepts
- Experimental design
- Key insights for report
- Grading rubric breakdown
- Writing tips

**Send this FIRST!**

---

### 2. **REPORT_TEMPLATE.md** ⭐ CRITICAL
**What it is:** Your report structure with 40% already written  
**Why send it:** Shows Gemini exactly what you need to complete  
**Size:** ~20 pages (partially filled)  
**Contains:**
- Draft Abstract
- Draft Introduction
- Related Work structure with citations
- Methods section (mostly complete)
- Empty Results section (you'll fill with experiment data)
- Outline for Discussion (needs writing)
- Connection to Course Concepts statement

**This is what Gemini will help you complete!**

---

### 3. **HOW_TO_RUN.md**
**What it is:** Complete experiment protocols with expected outcomes  
**Why send it:** Gemini can reference this when writing Methods & Results  
**Size:** ~30 pages  
**Contains:**
- Step-by-step experiment procedures
- Expected findings
- Data collection protocols
- Troubleshooting

**Helps Gemini understand your experimental design**

---

### 4. **Your Experiment Results** (After you run them)
**What to include:**
- **Screenshots:** 4-6 images showing different rankings
- **CSVs:** Exported article rankings from each experiment
- **experiment_notes.txt:** Your observations
  - Top 5 articles from each configuration
  - Which articles moved dramatically
  - Surprising findings
  - Patterns you noticed

**Format for Gemini:**
```
Experiment 1 Results:

Optimistic=100 Top 5:
1. [Article title] - Score: X
2. [Article title] - Score: Y
...

Urgent=100 Top 5:
1. [Article title] - Score: A
2. [Article title] - Score: B
...

Key Observations:
- Article "Climate Warning" moved from #12 to #1
- Solution-focused articles dropped significantly
- etc.
```

---

### 5. **Course Syllabus/Rubric** (If you have it)
**What it is:** Your CMPT419 project requirements PDF  
**Why send it:** Ensures Gemini writes to the rubric  
**Contains:**
- Grading breakdown
- Section requirements
- Word/page counts
- Citation expectations

---

## 📋 Optional Supporting Documents

### 6. **EXPERIMENTS.md**
- Detailed research protocols
- Send if Gemini needs more experiment context

### 7. **STATUS.md**
- Development decisions and timeline
- Send if Gemini asks about implementation choices

### 8. **classifier.py** (Code file)
- Technical implementation
- Send if Gemini needs algorithm details for Methods section

### 9. **data_loader.py** (Code file)
- Mock data design
- Send if Gemini asks about data collection

---

## ❌ DON'T Send These

**Not relevant for academic report:**
- ❌ API_KEY_GUIDE.md - Troubleshooting docs
- ❌ GITHUB_PUSH_GUIDE.md - Setup instructions
- ❌ QUICKSTART.md - User guide
- ❌ READY_TO_RUN.md - Verification summary
- ❌ TEST_RESULTS.md - Technical test logs
- ❌ app.py - Too long, not needed
- ❌ CHANGELOG.md - Development history

---

## 🎯 Recommended Workflow

### Step 1: Before Running Experiments (Now)

**Send to Gemini:**
1. PROJECT_SUMMARY_FOR_AI.md
2. REPORT_TEMPLATE.md
3. Course syllabus (if you have it)

**Ask Gemini:**
- "Review this project and report template. What should I focus on in my Discussion section?"
- "Can you help me refine my Abstract and Introduction?"
- "What critical arguments should I make based on the course concepts?"

---

### Step 2: After Running Experiments (Today)

**Send to Gemini:**
1. Your experiment screenshots
2. Your CSVs (or just copy/paste the rankings)
3. Your experiment_notes.txt with observations

**Ask Gemini:**
- "Here are my experiment results. Help me write the Results section."
- "How should I present this data in tables?"
- "What figures should I create from these screenshots?"

---

### Step 3: Writing Discussion (This Week)

**Send to Gemini:**
- Nothing new - it already has context

**Ask Gemini:**
- "Help me write the Discussion section focusing on the 'Hidden Control' argument"
- "How can I connect my findings to Hammoudeh & Lowd's training data influence?"
- "What limitations should I discuss honestly?"
- "How do I balance celebrating the project with critiquing it?"

---

### Step 4: Final Polish

**Ask Gemini:**
- "Review my complete report for coherence"
- "Check if all figures are referenced in text"
- "Suggest improvements to my conclusion"
- "Proofread for academic writing style"

---

## 💡 How to Prompt Gemini Effectively

### Good Prompts:

✅ **Specific:**
"Help me write 2-3 paragraphs for the Discussion section about how my project demonstrates Mazumder et al.'s data-centric AI principle. Use my experimental finding that the earthquake article ranked #3 under Optimistic but #1 under Urgent."

✅ **With context:**
"I'm writing an academic report for CMPT419. Here's my project summary [attach PROJECT_SUMMARY_FOR_AI.md]. Can you help me write the Discussion section? Focus on the 'Hidden Control' argument about training data influence."

✅ **With examples:**
"Here are my experiment results: [paste data]. Write a Results section in the style of academic papers, using tables and describing ranking changes quantitatively."

### Bad Prompts:

❌ **Too vague:**
"Write my report"

❌ **No context:**
"Explain my project"

❌ **Too broad:**
"Tell me everything I should write"

---

## 🎯 Example Prompt for Gemini

```
Hi Gemini! I'm working on my CMPT419 final project report and need help writing the Discussion section.

PROJECT CONTEXT:
I built a value-sensitive news ranking system that lets users control article rankings based on their values (Optimism, Education, Urgency, Controversy) rather than engagement metrics. It uses BART zero-shot classification to score articles, then ranks them based on user-defined weights.

ATTACHMENTS:
1. PROJECT_SUMMARY_FOR_AI.md - Complete project overview
2. REPORT_TEMPLATE.md - Report structure (Discussion section is mostly empty)
3. My experiment results (below)

EXPERIMENT RESULTS:
[paste your findings here]

WHAT I NEED:
Help me write 2-3 pages for the Discussion section covering:
1. How this demonstrates data-centric AI (Mazumder)
2. Human-centered AI balance (Shneiderman)
3. The "Hidden Control" argument - users control weights but designer controls semantics via BART's training data
4. Honest limitations (Western-centric values, training data opacity)
5. Future work

WRITING STYLE:
- Academic but accessible
- First person okay
- Cite readings frequently
- Be critical, not just celebratory
- Use specific examples from my experiments

Can you help me draft this?
```

---

## 📊 Priority for Report Sections

### HIGH PRIORITY (Do These First):
1. **Discussion** (8 points = 20% of grade) - MOST IMPORTANT
2. **Results** (4 points) - Needs your experiment data
3. **Abstract** (2 points) - Polish existing draft

### MEDIUM PRIORITY:
4. **Introduction** (4 points) - 80% done, just needs polish
5. **Visual Abstract** (2 points) - Easy to create
6. **Methods** (4 points) - Already excellent

### LOW PRIORITY (Already Done):
7. **Related Work** (4 points) - Structure ready
8. **Connection to Course** (4 points) - Statement ready
9. **Artifact** (8 points) - Code is complete

---

## ⏰ Time Estimates

**With Gemini's help:**
- Discussion section: 2-3 hours (vs 4-5 hours alone)
- Results section: 1 hour (vs 2 hours alone)
- Polish everything: 2 hours (vs 3 hours alone)

**Total report writing: 5-6 hours with AI help** (vs 9-10 hours alone)

---

## 🎉 You're Ready!

**Send these documents to Gemini:**
1. ✅ PROJECT_SUMMARY_FOR_AI.md
2. ✅ REPORT_TEMPLATE.md
3. ✅ HOW_TO_RUN.md
4. ✅ Your experiment results (after running)
5. ✅ Course syllabus (if available)

**Start with:** "Review my project and help me prioritize the Discussion section."

**Good luck! You've got a strong project - Gemini will help you articulate it clearly!** 🚀

