# 🚀 HOW TO RUN - Complete Step-by-Step Guide

**Last Updated:** November 24, 2024  
**Time Required:** 2-3 hours total  
**Prerequisites:** Windows PC, Internet connection, 2GB free disk space

---

## 📋 TABLE OF CONTENTS

1. [Initial Setup Verification](#step-1-initial-setup-verification)
2. [Test Individual Modules](#step-2-test-individual-modules)
3. [Run the Full Application](#step-3-run-the-full-application)
4. [Conduct Experiments](#step-4-conduct-experiments)
5. [Collect Data for Report](#step-5-collect-data-for-report)
6. [Troubleshooting](#step-6-troubleshooting)

---

## STEP 1: Initial Setup Verification

**Time:** 5 minutes  
**Goal:** Confirm environment is ready

### 1.1 Open PowerShell or Command Prompt

Press `Win + X` → Select "Windows PowerShell" or "Terminal"

### 1.2 Navigate to Project Directory

```powershell
cd C:\Users\Incre\OneDrive\Desktop\CMPT419_Project\value-news-feed
```

**Verify you're in the right place:**

```powershell
dir
```

**You should see:**

- `app.py`
- `classifier.py`
- `data_loader.py`
- `requirements.txt`
- `venv/` folder
- And other files

### 1.3 Activate Virtual Environment

```powershell
.\venv\Scripts\Activate.ps1
```

**Expected output:** Your prompt should now show `(venv)` at the start

**If you get an error about execution policy:**

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again.

### 1.4 Verify Dependencies

```powershell
pip list | findstr "streamlit transformers torch pandas"
```

**You should see:**

- streamlit (version ~1.51.0)
- transformers (version ~4.57.0)
- torch (version ~2.9.0)
- pandas (version ~2.3.0)

**If anything is missing:**

```powershell
pip install -r requirements.txt
```

✅ **Checkpoint:** Environment is ready!

---

## STEP 2: Test Individual Modules

**Time:** 15-20 minutes  
**Goal:** Verify each component works independently

### 2.1 Test Data Loader (5 minutes)

**Run the test:**

```powershell
python data_loader.py
```

**Expected Output:**

```
============================================================
Testing Data Loader Module
============================================================

[TEST 1] Mock Data Mode
------------------------------------------------------------
[INFO] Using mock data (no API key provided)
Status: success
Message: Using mock data - add API key for real news
Articles fetched: 5

First article:
  Title: Breakthrough in Solar Technology Could Power Cities at Night
  Source: Science Daily
  Description: Scientists develop revolutionary energy storage...
```

**What to check:**

- ✅ No errors appear
- ✅ 5 mock articles are displayed
- ✅ Each article has title, source, description

**Test with your NewsAPI key (optional):**

When prompted, paste your API key (get one free at https://newsapi.org):

```
Enter NewsAPI key (or press Enter to skip): [YOUR_KEY_HERE]
```

If you don't have a key, just press Enter to skip.

✅ **Checkpoint:** Data loader works!

---

### 2.2 Test Classifier (10-15 minutes)

**⚠️ IMPORTANT:** This will download ~1.6GB BART model on first run.  
Make sure you have:

- Internet connection
- 2GB free disk space
- 5-10 minutes for download

**Run the test:**

```powershell
python classifier.py
```

**Expected Output (First Time):**

```
============================================================
Testing Value Scoring Engine
============================================================

[TEST 1] Loading model...
------------------------------------------------------------
[INFO] Loading model: facebook/bart-large-mnli
[INFO] This may take 30-60 seconds on first run...

[Downloading model files... this takes 2-5 minutes]

[SUCCESS] Model loaded successfully!
[SUCCESS] Model loaded


[TEST 2] Scoring articles...
------------------------------------------------------------
[INFO] Scoring 3 articles against 3 values...
[INFO] Values: Optimistic, Educational, Urgent

[1/3] Scoring: Breakthrough in Renewable Energy: Solar Panels Now 50% More...
    Scores: {'Urgent': 0.86, 'Optimistic': 0.43, 'Educational': 0.01}

[2/3] Scoring: Breaking: Major Earthquake Strikes Region, Thousands Affected...
    Scores: {'Urgent': 0.98, 'Educational': 0.01, 'Optimistic': 0.00}

[3/3] Scoring: Understanding Machine Learning: A Comprehensive Guide...
    Scores: {'Educational': 0.99, 'Urgent': 0.11, 'Optimistic': 0.08}
[SUCCESS] Scored all articles!


[TEST 3] Calculating weighted scores...
------------------------------------------------------------

Scenario A: User prioritizes 'Optimistic' (100)
  #1 (Score: 42.8): Breakthrough in Renewable Energy...
  #2 (Score: 8.1): Understanding Machine Learning...
  #3 (Score: 0.1): Breaking: Major Earthquake...

Scenario B: User prioritizes 'Urgent' (100)
  #1 (Score: 98.4): Breaking: Major Earthquake...
  #2 (Score: 86.2): Breakthrough in Renewable Energy...
  #3 (Score: 11.0): Understanding Machine Learning...

============================================================
[SUCCESS] Value Scoring Engine tests complete!
============================================================

[KEY INSIGHT] Notice how the same articles rank differently
based on user values - this is DATA-CENTRIC AI in action!
```

**What to check:**

- ✅ Model downloads successfully (first time only)
- ✅ All 3 articles are scored
- ✅ Scores are between 0 and 100
- ✅ Rankings change between Scenario A and B
- ✅ **KEY:** Earthquake article ranks #1 under "Urgent" but #3 under "Optimistic"

**This is your "Mood Swing" effect!** Same data, different values, different rankings.

✅ **Checkpoint:** Classifier works! Model is cached for next use.

---

## STEP 3: Run the Full Application

**Time:** 10 minutes  
**Goal:** Test the complete Streamlit interface

### 3.1 Launch Streamlit App

**Run:**

```powershell
streamlit run app.py
```

**Expected Output:**

```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

Your browser should **automatically open** to the app.

**If browser doesn't open:**

- Manually go to: http://localhost:8501

### 3.2 Initial UI Check (2 minutes)

**What you should see:**

1. **Header:**

   - "📰 Value-Sensitive News Feed"
   - Subtitle: "Beyond Engagement: Rank news by your values, not clicks"

2. **Sidebar (left):**

   - "⚙️ Controls"
   - API Key input field
   - Topic search field (default: "Technology")
   - 4 value sliders (all at 50):
     - Optimistic
     - Educational
     - Urgent
     - Controversial
   - "🔍 Fetch & Score News" button

3. **Main Area (center):**
   - Welcome message
   - Instructions
   - Example configurations

**Take a screenshot:** This is your "initial state" screenshot.

✅ **Checkpoint:** UI loads correctly!

---

### 3.3 Test with Mock Data (5 minutes)

**Actions:**

1. **Leave API key blank** (or enter nothing)
2. **Leave topic as "Technology"**
3. **Leave all sliders at 50**
4. **Click "🔍 Fetch & Score News"**

**Expected behavior:**

1. **Status message appears:** "🔄 Fetching articles..."
2. **Model loads:** "🤖 Scoring 10 articles with AI model..." (takes 10-30 seconds)
3. **Success message:** "✅ Successfully scored 10 articles!"
4. **Summary metrics appear:**

   - Total Articles: 10
   - Avg Score: ~50/100
   - Top Priority: (varies)
   - Weight: (varies)

5. **Article cards appear below:**
   - Each shows: #Rank, Score, Title, Source, Date, Description
   - Each has a horizontal bar chart showing value scores
   - Articles are ranked by weighted score

**What to check:**

- ✅ 10 articles are displayed
- ✅ Each article has a score (0-100)
- ✅ Value breakdown bars are visible
- ✅ Articles are in descending score order

### 3.4 Test Slider Interaction (3 minutes)

**This is the MOST IMPORTANT TEST!**

**Actions:**

1. **Move "Optimistic" slider to 100**
2. **Move all other sliders to 0**

**Expected behavior:**

- Articles **instantly re-rank** (< 1 second)
- Articles with high "Optimistic" scores move to top
- Score badges update immediately
- NO loading spinner (it's just math, not AI re-inference)

**Now try:**

1. **Move "Urgent" slider to 100**
2. **Move "Optimistic" to 0**

**Expected behavior:**

- Different articles move to top
- Articles about disasters/warnings rank higher
- Re-ranking is instant

**Test all sliders:**

- Adjust each slider individually
- Confirm articles re-rank each time
- Confirm it's instantaneous (no delay)

**This demonstrates your key innovation:** User control + instant feedback!

✅ **Checkpoint:** Interactive features work perfectly!

---

### 3.5 Test CSV Export (2 minutes)

**Actions:**

1. Scroll to bottom of results
2. Find "💾 Export Results" section
3. Click "📥 Download as CSV"

**Expected behavior:**

- File downloads: `news_ranked_Technology_YYYYMMDD_HHMMSS.csv`
- Open it in Excel or text editor

**CSV should contain:**

- Rank, Title, Source, URL, Weighted Score
- Individual value scores (Optimistic, Educational, Urgent, Controversial)

✅ **Checkpoint:** Export works!

---

## STEP 4: Conduct Experiments

**Time:** 1-2 hours  
**Goal:** Generate data for your report's Results section

### 🧪 EXPERIMENT 1: The "Mood Swing" Test

**Research Question:** Does the same dataset produce different rankings when users prioritize different values?

#### Part A: Optimistic Configuration

**Setup:**

1. In sidebar, set Topic: **"Climate Change"**
2. Set sliders:
   - Optimistic: **100**
   - Educational: **0**
   - Urgent: **0**
   - Controversial: **0**
3. Click "🔍 Fetch & Score News"
4. Wait 20-30 seconds for results

**Data Collection:**

**📸 Screenshot 1:** Full page showing top 5 articles

- **Filename:** `assets/experiment1_optimistic_full.png`
- **What to capture:** Header, sliders, top 5 article cards with scores

**📋 Record in Notebook:**

Create a table like this:

| Rank | Article Title | Source   | Weighted Score | Opt | Edu | Urg | Con |
| ---- | ------------- | -------- | -------------- | --- | --- | --- | --- |
| 1    | [Copy title]  | [Source] | [Score]        | [%] | [%] | [%] | [%] |
| 2    | ...           | ...      | ...            | ... | ... | ... | ... |
| 3    | ...           | ...      | ...            | ... | ... | ... | ... |
| 4    | ...           | ...      | ...            | ... | ... | ... | ... |
| 5    | ...           | ...      | ...            | ... | ... | ... | ... |

**Observations to note:**

- What themes dominate the top results? (solutions, innovations, positive developments?)
- Are there any disaster/warning articles? If so, what rank?

**📥 Export CSV:**

- Click "Download as CSV"
- **Filename:** `experiment1_climate_optimistic.csv`
- Save to `assets/` folder

---

#### Part B: Urgent Configuration

**Setup:**

1. **DO NOT re-fetch news** (use same articles)
2. Adjust sliders:
   - Optimistic: **0**
   - Educational: **0**
   - Urgent: **100**
   - Controversial: **0**

**Watch what happens:**

- Articles should **instantly re-rank**
- No loading spinner (proves it's not re-running AI)

**Data Collection:**

**📸 Screenshot 2:** Full page showing top 5 articles

- **Filename:** `assets/experiment1_urgent_full.png`

**📋 Record in Notebook:**

Same table format as Part A.

**Observations to note:**

- What themes dominate now? (crises, warnings, urgent calls to action?)
- Are any articles from Part A's top 5 still in top 5?
- **KEY FINDING:** Note any article that ranked high in Part A but low in Part B (or vice versa)

**📥 Export CSV:**

- **Filename:** `experiment1_climate_urgent.csv`

---

#### Part C: Analysis (Do this later for report)

**Compare the two configurations:**

**Create a comparison table:**

| Article Title | Rank (Opt=100) | Rank (Urg=100) | Change |
| ------------- | -------------- | -------------- | ------ |
| Article A     | 1              | 15             | ↓14    |
| Article B     | 12             | 2              | ↑10    |
| ...           | ...            | ...            | ...    |

**Key metrics to calculate:**

- How many articles moved by 5+ positions?
- Which article had the largest rank change?
- Average rank change?

**Key insight for report:**

> "Article '[TITLE]' ranked #[X] under Optimistic=100 but #[Y] under Urgent=100, demonstrating that 'good data' is relative to evaluation criteria (Mazumder et al., 2023)."

✅ **Experiment 1 Complete!**

---

### 🧪 EXPERIMENT 2: The "Clickbait Filter" Test

**Research Question:** Does prioritizing "Educational" value filter out sensationalist content?

#### Setup:

1. In sidebar, set Topic: **"Technology"**
2. Click "🔍 Fetch & Score News"
3. Wait for results

#### Part A: Baseline (Balanced)

**Setup:**

1. Set all sliders to **50** (balanced)

**Data Collection:**

**📸 Screenshot 3:** Top 10 articles

- **Filename:** `assets/experiment2_baseline.png`

**📋 Record headlines:**

- Copy all 10 article titles
- Note which ones seem sensationalist vs. educational
- Sensationalist patterns: "You won't believe...", "SHOCKING", "This one trick...", question-based clickbait

---

#### Part B: Educational Priority

**Setup:**

1. Adjust sliders:
   - Optimistic: **0**
   - Educational: **100**
   - Urgent: **0**
   - Controversial: **0**

**Watch articles re-rank instantly!**

**Data Collection:**

**📸 Screenshot 4:** Top 10 articles (after re-ranking)

- **Filename:** `assets/experiment2_educational.png`

**📋 Create comparison table:**

| Article Title               | Rank (Baseline) | Rank (Edu=100) | Type        | Change |
| --------------------------- | --------------- | -------------- | ----------- | ------ |
| "You Won't Believe..."      | 3               | 15             | Clickbait   | ↓12    |
| "Understanding AI: A Guide" | 8               | 1              | Educational | ↑7     |
| ...                         | ...             | ...            | ...         | ...    |

**Observations:**

- Which article types rose to top? (explainers, guides, tutorials?)
- Which dropped? (sensational, vague, curiosity-gap headlines?)
- Are there any surprises?

**📥 Export CSV:**

- **Filename:** `experiment2_tech_educational.csv`

**Key insight for report:**

> "When Educational=100, sensationalist headlines like '[TITLE]' dropped from rank #[X] to #[Y], while explanatory content like '[TITLE]' rose from #[A] to #[B]. This demonstrates value-sensitive filtering in action, contrasting with Zhu et al.'s argument that algorithms should serve user intent (learning) not impulse (curiosity)."

✅ **Experiment 2 Complete!**

---

### 🧪 EXPERIMENT 3: Cross-Topic Consistency (Optional)

**Research Question:** Are value labels semantically consistent across topics?

**Quick test:**

1. Search: **"Climate Change"**
2. Set Optimistic: **80**, Educational: **60**, others: **20**
3. Note top article's value scores

4. Search: **"Artificial Intelligence"**
5. Use same slider config
6. Note top article's value scores

7. Search: **"Healthcare"**
8. Use same slider config
9. Note top article's value scores

**What to check:**

- Do solution-oriented articles consistently score high on "Optimistic"?
- Do explainer articles consistently score high on "Educational"?
- Any anomalies?

**If time permits:** Take screenshots, create comparison table.

✅ **Experiment 3 Complete (Optional)**

---

## STEP 5: Collect Data for Report

**Time:** 30 minutes  
**Goal:** Organize all experimental data for easy report writing

### 5.1 Create Master Data File

**Open a new text document:** `experiment_notes.txt`

**Copy and paste all your observations:**

```
EXPERIMENT 1: MOOD SWING TEST
==============================

Topic: Climate Change
Date: [Today's date]
Total articles: 10

CONFIGURATION A - OPTIMISTIC=100
---------------------------------
Top 5 Articles:
1. [Title] | Source: [X] | Score: [Y] | Opt:[A]% Edu:[B]% Urg:[C]% Con:[D]%
2. ...
3. ...
4. ...
5. ...

Key observation: Most articles about solutions, innovations, hope.

CONFIGURATION B - URGENT=100
-----------------------------
Top 5 Articles:
1. [Title] | Source: [X] | Score: [Y] | Opt:[A]% Edu:[B]% Urg:[C]% Con:[D]%
2. ...
3. ...
4. ...
5. ...

Key observation: Most articles about disasters, warnings, crises.

COMPARISON
----------
Article "[TITLE]" moved from rank #1 (Opt) to rank #15 (Urg)
Article "[TITLE]" moved from rank #12 (Opt) to rank #2 (Urg)

INSIGHT: Same data, different values = radically different information environment.


EXPERIMENT 2: CLICKBAIT FILTER
===============================

Topic: Technology
Date: [Today's date]
Total articles: 10

BASELINE (All=50)
-----------------
[List top 5 with notes on clickbait vs educational]

EDUCATIONAL=100
---------------
[List top 5 showing educational content rose]

CHANGES
-------
Clickbait headline "[TITLE]" dropped by 12 positions
Educational article "[TITLE]" rose by 7 positions

INSIGHT: Educational weighting filters sensationalism.
```

**Save this file** - you'll use it to fill in REPORT_TEMPLATE.md later.

---

### 5.2 Organize Screenshots

**Check your `assets/` folder contains:**

```
assets/
├── experiment1_optimistic_full.png
├── experiment1_urgent_full.png
├── experiment2_baseline.png
├── experiment2_educational.png
├── experiment1_climate_optimistic.csv
├── experiment1_climate_urgent.csv
└── experiment2_tech_educational.csv
```

**If any are missing:** Re-run that part of the experiment.

---

### 5.3 Create Annotated Screenshots (For Report)

**Open each screenshot in an image editor** (Paint, PowerPoint, Photoshop, etc.)

**Add annotations:**

**For experiment1_optimistic_full.png:**

- Draw arrow pointing to top article: "Ranks #1: Solution-focused"
- Draw arrow to sliders: "Optimistic=100, others=0"
- Highlight the score: "Score: 85/100"

**For experiment1_urgent_full.png:**

- Draw arrow: "Ranks #1: Crisis-focused"
- Circle slider showing "Urgent=100"
- Note: "Same data, different ranking!"

**Save annotated versions:**

- `experiment1_optimistic_annotated.png`
- `experiment1_urgent_annotated.png`
- etc.

**These annotated screenshots go in your report!**

---

## STEP 6: Troubleshooting

### Problem: "streamlit: command not found"

**Solution:**

```powershell
# Make sure venv is activated
.\venv\Scripts\Activate.ps1

# If still not working, install streamlit
pip install streamlit
```

---

### Problem: "Model download failed"

**Solution:**

1. Check internet connection
2. Check you have 2GB free disk space:
   ```powershell
   Get-PSDrive C
   ```
3. Try downloading model manually:
   ```powershell
   python -c "from transformers import pipeline; pipeline('zero-shot-classification', model='facebook/bart-large-mnli')"
   ```

---

### Problem: "App is very slow"

**Expected behavior:**

- First fetch: 20-30 seconds (model loads + scores articles)
- Slider changes: < 1 second (just math)

**If slower:**

- Close other applications
- Use mock data (faster, no API needed)
- Reduce max_articles to 5 in data_loader.py (line 115)

---

### Problem: "Articles not re-ranking when I move sliders"

**Check:**

1. Did you click "Fetch & Score News" first?
2. Are articles displayed below sliders?
3. Try moving slider all the way to 0 or 100 (subtle changes might not be visible)

**If still broken:**

- Refresh browser (F5)
- Stop Streamlit (Ctrl+C) and restart

---

### Problem: "No articles found for topic"

**Solution:**

1. Use mock data mode (leave API key blank)
2. Try different topic (simpler terms work better):
   - ✅ Good: "Technology", "Climate", "Sports"
   - ❌ Bad: "Quantum computing in healthcare applications"

---

### Problem: "CSV won't download"

**Solution:**

1. Check browser's download settings
2. Try different browser
3. Look in your Downloads folder - it might be there

---

## 📊 FINAL CHECKLIST

After completing all steps, verify:

- [x] All 3 modules tested independently
- [x] Streamlit app runs without errors
- [x] Sliders cause instant re-ranking
- [x] Experiment 1 completed (Mood Swing)
  - [x] Screenshots captured
  - [x] CSVs exported
  - [x] Observations recorded
- [x] Experiment 2 completed (Clickbait Filter)
  - [x] Screenshots captured
  - [x] CSVs exported
  - [x] Observations recorded
- [x] All data organized in `assets/` folder
- [x] Notes compiled in text file
- [x] Annotated screenshots created

---

## 🎯 NEXT STEPS

**You're now ready to write your report!**

1. **Open:** `REPORT_TEMPLATE.md`
2. **Fill in Section 4 (Results):**

   - Copy data from your experiment notes
   - Insert screenshots as figures
   - Describe findings quantitatively

3. **Fill in Section 5 (Discussion):**

   - Use the 5 themes outlined
   - Reference your experimental findings
   - Quote course readings directly
   - Be honest about limitations

4. **Create Visual Abstract:**

   - Use draw.io or Figma
   - Show: NewsAPI → BART → Sliders → Rankings

5. **Polish and submit!**

---

## 💡 TIPS FOR SUCCESS

### During Experiments:

- **Take more screenshots than you think you need**
- **Write observations immediately** (you'll forget later)
- **Test with mock data first** (faster, more reliable for demo)
- **Note unexpected findings** (these make great discussion points!)

### For Report:

- **Use specific numbers:** "Article X moved from rank #1 to #15"
- **Quote directly:** Find relevant quotes in course readings
- **Connect to experiments:** "This is consistent with Shneiderman's..."
- **Be honest:** Acknowledge what didn't work perfectly

### For Demo:

- **Practice the "Mood Swing" effect** - it's your killer demo
- **Have backup screenshots** in case live demo fails
- **Use mock data for presentations** (no internet needed, faster)

---

## 🎉 YOU'RE DONE!

You now have:
✅ Working code (tested)  
✅ Experimental data (collected)  
✅ Screenshots (captured)  
✅ Observations (documented)

**Time to write that A+ report!** 📝

Good luck! 🚀
