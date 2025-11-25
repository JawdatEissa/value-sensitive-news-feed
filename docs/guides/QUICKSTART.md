# Quick Start Guide - Value-Sensitive News Feed

## 🚀 Get Running in 5 Minutes

### Step 1: Navigate to Project Directory
```bash
cd value-news-feed
```

### Step 2: Activate Virtual Environment

**Windows:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### Step 3: Run the App
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

### Step 4: Try it Out!

1. **No API Key Needed for Demo**: Just leave the API key field blank - it will use mock data
2. **Search a Topic**: Try "Climate Change" or "Technology"
3. **Adjust Values**: Move the sliders to see articles re-rank in real-time!
4. **Click "Fetch & Score News"**: Wait 10-20 seconds for first-time model download

---

## 📸 Running Experiments (For Report)

### Experiment 1: Mood Swing Test

1. Search topic: **"Climate Change"**
2. Click "Fetch & Score News"
3. Wait for articles to load and score

**Configuration A - Optimistic:**
- Set Optimistic = 100
- Set all others = 0
- Take screenshot of top 5 results
- Save as `assets/experiment1_optimistic.png`

**Configuration B - Urgent:**
- Set Urgent = 100  
- Set all others = 0
- Take screenshot of top 5 results
- Save as `assets/experiment1_urgent.png`

**Export Data:**
- Click "Download as CSV"
- Save for each configuration

### Experiment 2: Clickbait Filter

1. Search topic: **"Technology"**
2. **Baseline**: Set all sliders = 50
3. Take screenshot
4. **Educational**: Set Educational = 100, others = 0
5. Take screenshot showing how clickbait drops
6. Save as `assets/experiment2_educational.png`

---

## 🐛 Troubleshooting

### "ModuleNotFoundError"
```bash
pip install -r requirements.txt
```

### "Model Download Failing"
- Check internet connection
- Requires ~2GB disk space
- May take 2-5 minutes on first run

### "API Rate Limit"
- Use mock data mode (leave API key blank)
- Or wait 24 hours for rate limit reset

### "App Won't Open"
```bash
# Check if port 8501 is available
streamlit run app.py --server.port 8502
```

---

## 🎥 Recording Demo Video

### Option 1: Windows Game Bar
1. Press `Win + G`
2. Click record button
3. Interact with app for 30-60 seconds
4. Stop recording (saves to Videos/Captures)

### Option 2: OBS Studio
1. Download OBS (free)
2. Add "Display Capture" source
3. Click "Start Recording"
4. Show:
   - Adjusting sliders
   - Articles re-ranking
   - Value breakdown charts
5. Export as MP4

### What to Show in Video (60 seconds)
- 0:00-0:10: Show interface, explain concept
- 0:10-0:25: Adjust Optimistic slider, show re-ranking
- 0:25-0:40: Adjust Urgent slider, show different results
- 0:40-0:60: Zoom into value breakdown for one article

---

## 📝 Testing Individual Modules

### Test Data Loader
```bash
python data_loader.py
```
Expected: Shows mock articles

### Test Classifier
```bash
python classifier.py
```
Expected: Downloads model (first time), scores 3 test articles, shows how rankings change

---

## 🔧 Development Commands

### Install New Package
```bash
pip install package_name
pip freeze > requirements.txt
```

### Run Linter
```bash
pip install black
black data_loader.py classifier.py app.py
```

### Check Dependencies
```bash
pip list
```

---

## 📦 Preparing for Submission

### 1. Generate PDF Report
- Write report using REPORT_TEMPLATE.md
- Convert to PDF (use Pandoc, Google Docs, or LaTeX)
- Name it: `YourName_ValueSensitiveNewsFeed_Report.pdf`

### 2. Create Submission Folder
```
submission/
├── report.pdf
├── README.md (copy from project)
├── demo_video.mp4
├── github_link.txt (contains repo URL)
└── code.zip (entire value-news-feed folder)
```

### 3. Commit to GitHub
```bash
git add .
git commit -m "Final submission: Value-Sensitive News Feed"
git push origin main
```

### 4. Make Repo Public
- Go to GitHub repo settings
- Change visibility to Public
- Copy repo URL

### 5. Submit to Canvas
- Upload submission folder as ZIP
- Or upload individual files
- Make sure deadline is Dec 2, 23:59

---

## ✅ Pre-Submission Checklist

- [ ] App runs without errors
- [ ] Experiments completed and screenshots saved
- [ ] Demo video recorded (30-60 seconds)
- [ ] Report written (8-12 pages)
- [ ] Visual abstract created
- [ ] Code committed to GitHub
- [ ] Repository is public
- [ ] README is comprehensive
- [ ] All citations included
- [ ] Contribution statement written
- [ ] Proofread report for typos
- [ ] PDF generated and checked
- [ ] Submitted to Canvas before Dec 2

---

## 🎯 Expected Performance

### First Run (Cold Start)
- Model download: 2-5 minutes (one-time)
- Article scoring: 10-20 seconds (10 articles)

### Subsequent Runs
- Model loading: 5-10 seconds (cached)
- Article scoring: 10-20 seconds
- **Slider changes: < 0.1 seconds** (instant re-ranking)

### System Requirements
- Python 3.8+
- 2GB disk space (for model)
- 4GB RAM minimum
- Internet connection (for API/model download)

---

## 📚 Additional Resources

- **NewsAPI Docs**: https://newsapi.org/docs/
- **BART Model**: https://huggingface.co/facebook/bart-large-mnli
- **Streamlit Docs**: https://docs.streamlit.io/
- **Project Plan**: See `PROJECT_PLAN.md` for detailed phase-by-phase guide
- **Experiments**: See `EXPERIMENTS.md` for detailed protocol
- **Report Template**: See `REPORT_TEMPLATE.md` for full structure

---

**Questions?** Check PROJECT_PLAN.md or course materials!

**Good luck! 🚀**

