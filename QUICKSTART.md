# 🚀 Quick Start: GitHub Automated Scraping

## The Fastest Way (3 Steps)

### 1️⃣ Run Setup Script

```bash
chmod +x setup_github.sh
./setup_github.sh
```

Follow the prompts to configure git.

### 2️⃣ Create GitHub Repository

1. Go to https://github.com/new
2. Name it `maine-campaign-events`
3. **Don't** check any boxes
4. Click "Create repository"

### 3️⃣ Push and Enable

```bash
git push -u origin main
```

Then:
1. Go to `https://github.com/YOUR-USERNAME/maine-campaign-events/settings/actions`
2. Select "Read and write permissions"
3. Save

**Done!** Your scraper runs automatically every day at 6 AM UTC.

---

## Manual Setup (No Script)

### Option 1: Command Line

```bash
# 1. Initialize
git init
git add .
git commit -m "Initial commit"

# 2. Connect to GitHub (create repo first on github.com/new)
git remote add origin https://github.com/YOUR-USERNAME/maine-campaign-events.git
git branch -M main
git push -u origin main

# 3. Enable Actions at: github.com/YOUR-USERNAME/maine-campaign-events/settings/actions
```

### Option 2: GitHub Desktop

1. Download [GitHub Desktop](https://desktop.github.com)
2. File → Add Local Repository → Select scraper folder
3. Click "Publish repository"
4. Enable Actions at repository settings

---

## ✅ Verify It's Working

1. Go to `Actions` tab in your repo
2. Click "Daily Campaign Event Scraper"
3. Click "Run workflow" → "Run workflow"
4. Wait ~1-2 minutes
5. Check for `campaign_events.xlsx` in your repo

---

## 📥 Get Your Data

**Every day, the scraper updates the Excel file automatically!**

**Download it:**
- Browse to your repo
- Click `campaign_events.xlsx`
- Click "Download"

**Or clone:**
```bash
git clone https://github.com/YOUR-USERNAME/maine-campaign-events.git
```

---

## ⚙️ Customize Schedule

Edit `.github/workflows/scraper.yml`:

```yaml
schedule:
  - cron: '0 14 * * *'  # 2 PM UTC (9 AM EST)
```

Use [crontab.guru](https://crontab.guru) to create schedules.

---

## 🆘 Troubleshooting

**Workflow not running?**
- Check Actions are enabled: Settings → Actions
- Verify `.github/workflows/scraper.yml` exists

**Scraper fails?**
- Check logs: Actions → Click failed run
- Verify API endpoints haven't changed

**Can't commit results?**
- Settings → Actions → "Read and write permissions"

---

## 📚 Full Documentation

- **GITHUB_SETUP.md** - Complete setup guide
- **README.md** - Local usage and testing
- **TEST_COVERAGE.md** - Unit test details

---

## 💰 Cost

**FREE** on GitHub:
- Public repos: Unlimited Actions minutes
- Private repos: 2,000 minutes/month
- This scraper uses ~2 min/day = 60 min/month ✓

---

**Need help?** See GITHUB_SETUP.md for detailed instructions!
