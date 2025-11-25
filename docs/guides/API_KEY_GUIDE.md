# 🔑 API Key Setup & Verification Guide

## How to Know if Your API Key is Working

### Quick Visual Indicators (New Features!)

I've updated the app with **3 clear indicators** to show you if your API key is working:

#### 1. **Sidebar Status Indicator** ✨ NEW!
As soon as you enter your API key in the sidebar, you'll see one of these messages:

- ✅ **Green Success**: "API key detected - Will fetch REAL news" → Your key looks valid!
- ⚠️ **Yellow Warning**: "API key seems too short - Check your key" → Key format is wrong
- ℹ️ **Blue Info**: "No API key - Using demo/mock data" → No key entered

#### 2. **Test API Key Button** 🧪 NEW!
Right below your API key input, you'll now see a **"🧪 Test API Key"** button.

**How to use it:**
1. Enter your API key in the text box
2. Click the "🧪 Test API Key" button
3. Wait 2-3 seconds for the result

**You'll see one of these results:**

- ✅ **"API key works! Real news will be fetched."** → Perfect! You're good to go!
- ❌ **"Invalid API key"** → The key is wrong. Check it at newsapi.org
- ⚠️ **"API rate limit reached"** → Key is valid but you've used your daily quota
- ❌ **"API Error: [message]"** → Some other issue (network, server, etc.)

#### 3. **Data Source Badge in Results** 📡 NEW!
After fetching articles, you'll see a prominent badge showing:

- **Green:** "📡 Data Source: **REAL NEWS** from NewsAPI" → You got real articles!
- **Blue:** "🎭 Data Source: **DEMO/MOCK DATA**" → Still using fake data

---

## Step-by-Step: Testing Your API Key

### Option A: Quick Test (30 seconds)

1. **Launch the app:**
   ```powershell
   cd C:\Users\Incre\OneDrive\Desktop\CMPT419_Project\value-news-feed
   .\venv\Scripts\Activate.ps1
   streamlit run app.py
   ```

2. **Enter your API key** in the sidebar text box

3. **Look for the green checkmark:**
   - If you see ✅ "API key detected", proceed to step 4
   - If you see ⚠️ "API key seems too short", double-check your key

4. **Click "🧪 Test API Key" button**
   - Wait 2-3 seconds
   - Read the result message

5. **Done!** 
   - If test passed → Your key works! 🎉
   - If test failed → See troubleshooting below ⬇️

---

### Option B: Full Test (fetch actual articles)

1. **Launch the app** (same as above)

2. **Enter your API key** in the sidebar

3. **Enter a search topic** (e.g., "Technology", "Climate Change")

4. **Click "Fetch & Score News"** button

5. **Watch for the success message:**
   - If you see: ✅ "Fetched X articles about 'Topic' (Using REAL NewsAPI data)" → **IT WORKS!** 🎉
   - If you see: ℹ️ "Using mock data - add API key for real news" → Key didn't work

6. **Check the Data Source Badge:**
   - After articles load, scroll to the results
   - Look for the green badge: "📡 Data Source: **REAL NEWS** from NewsAPI"
   - If you see blue badge instead, something went wrong

---

## How to Get a NewsAPI Key

If you don't have a key yet:

1. Go to: https://newsapi.org
2. Click **"Get API Key"** (top right)
3. Sign up for a **free account**
4. Verify your email
5. Copy your API key (format: `xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx` - 32 characters)
6. Paste it in the app

**Free tier limits:**
- 100 requests per day
- Perfect for this project!

---

## Troubleshooting

### ❌ "Invalid API key"

**Cause:** The key is incorrect or hasn't been activated yet.

**Solutions:**
1. Log in to https://newsapi.org/account
2. Copy the key again (watch for extra spaces)
3. Make sure you verified your email after signing up
4. Wait 5 minutes after signing up (activation delay)

---

### ⚠️ "API rate limit reached"

**Cause:** You've made 100+ requests today (free tier limit).

**Solutions:**
1. **Wait until tomorrow** (limit resets at midnight UTC)
2. **Use mock data for now** (leave API key blank)
3. **For experiments:** Use mock data - it's designed to be realistic!

---

### ⚠️ "API key seems too short"

**Cause:** The key you entered is incomplete or has the wrong format.

**Solutions:**
1. NewsAPI keys are **exactly 32 characters** (letters and numbers)
2. Check for missing characters at the start or end
3. Make sure you didn't copy "API Key:" text before the actual key

---

### ℹ️ Still seeing "Using demo/mock data" after entering key

**Possible causes:**
1. Extra spaces before/after the key → Remove them
2. Key is actually the string "your_api_key_here" → Replace with real key
3. API key field is password-protected → You won't see what you typed (that's normal!)
4. You clicked "Fetch" before entering the key → Enter key first, then click

**To verify:**
1. Clear the API key field completely
2. Paste your key again (Ctrl+V)
3. Click "🧪 Test API Key" button
4. Read the result

---

## What's the Difference?

### With REAL API Key:
- ✅ Fresh, current news articles (published today/yesterday)
- ✅ Search any topic you want ("AI", "Sports", "Politics", etc.)
- ✅ Articles match your search query
- ✅ Different results every time
- ⚠️ Limited to 100 requests/day
- ⚠️ Requires internet connection

### With MOCK Data (no key):
- ✅ Instant results, no waiting
- ✅ Works offline
- ✅ Unlimited usage
- ✅ Covers diverse value dimensions (optimistic, urgent, educational, clickbait)
- ⚠️ Same 10 articles every time
- ⚠️ Articles don't match your search topic
- ⚠️ Not "real" current news

**For your CMPT419 project:** Mock data is **perfectly fine**! It's designed to demonstrate the "Mood Swing" effect clearly. You don't need real API for a good grade.

---

## For Your Experiments

### Experiment 1: "Mood Swing" Test
- **Can use mock data** ✅ (works great!)
- **Or use real API** ✅ (search "Climate Change")

### Experiment 2: "Clickbait Filter"
- **Can use mock data** ✅ (includes clickbait examples)
- **Or use real API** ✅ (search "Technology")

**Recommendation:** Start with mock data to verify everything works, then try real API if you want current articles for your report.

---

## Quick Reference

| Indicator | Mock Data | Real API (Working) | API Key Invalid |
|-----------|-----------|-------------------|-----------------|
| **Sidebar Status** | ℹ️ Blue "No API key" | ✅ Green "API key detected" | ⚠️ Yellow "seems too short" |
| **Test Button** | (not shown) | ✅ "API key works!" | ❌ "Invalid API key" |
| **Fetch Message** | ℹ️ "Using mock data" | ✅ "[SUCCESS] Fetched X articles (Using REAL NewsAPI data)" | ℹ️ "[ERROR] Invalid API key" + fallback to mock |
| **Data Source Badge** | 🎭 Blue "DEMO/MOCK DATA" | 📡 Green "REAL NEWS from NewsAPI" | 🎭 Blue "DEMO/MOCK DATA" |
| **Article Titles** | Always same 10 | Fresh, current titles | Same 10 (fallback) |

---

## Still Having Issues?

1. **Take a screenshot** of:
   - The sidebar (showing your API key status)
   - The error message (if any)
   - The Data Source Badge

2. **Check these files for error logs:**
   - Look at the terminal/PowerShell where you ran `streamlit run app.py`
   - Look for lines starting with `[ERROR]` or `[WARNING]`

3. **Try the test script:**
   ```powershell
   python data_loader.py
   ```
   This will test the data fetching without the UI.

---

## Summary: How to Know It's Working

**✅ Your API key is working if you see ALL of these:**

1. Green checkmark in sidebar: "API key detected - Will fetch REAL news"
2. Test button says: "API key works! Real news will be fetched."
3. After fetching: "✅ [SUCCESS] Fetched X articles about 'Topic' (Using REAL NewsAPI data)"
4. Data Source Badge is green: "📡 Data Source: **REAL NEWS** from NewsAPI"
5. Article titles are different from the mock data examples

**If you see ANY blue "mock data" or "demo data" messages, you're NOT using the real API.**

---

**Good luck! 🚀**

