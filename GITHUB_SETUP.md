# Running the Campaign Scraper on GitHub

This guide shows you how to set up automated daily scraping using GitHub Actions.

## 🚀 Quick Setup (5 minutes)

### Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Name your repository (e.g., `maine-campaign-events`)
3. Choose **Public** or **Private**
4. **DO NOT** initialize with README (we already have one)
5. Click "Create repository"

### Step 2: Upload Your Files

**Option A: Using Git Command Line**

```bash
# Navigate to your scraper directory
cd /path/to/scraper

# Initialize git repository
git init

# Add all files
git add .

# Commit files
git commit -m "Initial commit: Campaign event scraper"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/maine-campaign-events.git

# Push to GitHub
git branch -M main
git push -u origin main
```

**Option B: Using GitHub Desktop**

1. Download [GitHub Desktop](https://desktop.github.com)
2. Click "File" → "Add Local Repository"
3. Select your scraper folder
4. Click "Publish repository"

**Option C: Using GitHub Web Interface**

1. On your repository page, click "uploading an existing file"
2. Drag and drop all files:
   - `campaign_scraper.py`
   - `test_campaign_scraper.py`
   - `run_scraper.py`
   - `schedule_scraper.py`
   - `requirements.txt`
   - `README.md`
   - `.gitignore`
   - `.github/workflows/scraper.yml`
3. Commit files

### Step 3: Enable GitHub Actions

1. Go to your repository on GitHub
2. Click the "Actions" tab
3. Click "I understand my workflows, go ahead and enable them"

### Step 4: Configure Repository Settings

**Enable Workflow Permissions:**

1. Go to repository "Settings"
2. Click "Actions" → "General" (left sidebar)
3. Scroll to "Workflow permissions"
4. Select "Read and write permissions"
5. Check "Allow GitHub Actions to create and approve pull requests"
6. Click "Save"

### Step 5: Test the Workflow

**Manual Test Run:**

1. Go to "Actions" tab
2. Click "Daily Campaign Event Scraper" workflow
3. Click "Run workflow" dropdown
4. Click green "Run workflow" button
5. Wait 1-2 minutes and refresh to see results

## 📅 Automated Daily Runs

The scraper will now run automatically:
- **Time**: 6:00 AM UTC daily (1 AM EST)
- **Frequency**: Every day
- **Output**: Updates `campaign_events.xlsx` in the repository

## 📥 Accessing Results

### Option 1: Download from GitHub

1. Go to your repository
2. Click on `campaign_events.xlsx`
3. Click "Download" button

### Option 2: Clone Repository

```bash
git clone https://github.com/YOUR-USERNAME/maine-campaign-events.git
cd maine-campaign-events
# Open campaign_events.xlsx
```

### Option 3: View in Browser

GitHub shows a preview of Excel files directly in the browser!

## 🔔 Get Notifications

**Email Notifications:**

1. Go to repository "Settings"
2. Click "Notifications" (left sidebar)
3. Enable "Actions" notifications

**GitHub Mobile App:**

Download the GitHub app to get push notifications for workflow runs.

## 🛠️ Customization

### Change Scraping Time

Edit `.github/workflows/scraper.yml`:

```yaml
schedule:
  # Run at 2 PM UTC (9 AM EST)
  - cron: '0 14 * * *'
```

[Cron syntax help](https://crontab.guru/)

### Run Multiple Times Per Day

```yaml
schedule:
  - cron: '0 6 * * *'   # 6 AM UTC
  - cron: '0 18 * * *'  # 6 PM UTC
```

### Change Branch

If you want to use a different branch:

```yaml
on:
  push:
    branches: [ main ]  # Change to your branch name
```

## 📊 Monitoring

### View Workflow Logs

1. Go to "Actions" tab
2. Click on a workflow run
3. Click "scrape" job
4. Expand steps to see detailed logs

### Check Success/Failure

- Green checkmark ✓ = Success
- Red X ✗ = Failed
- Yellow circle = Running

## 🔧 Troubleshooting

### Workflow Not Running

**Check:**
1. Actions are enabled in Settings → Actions
2. `.github/workflows/scraper.yml` is in the repository
3. File has correct YAML syntax

### Scraper Fails

**Common issues:**
1. **Rate limiting**: Add delays between requests
2. **Changed website**: Update selectors in scraper code
3. **Missing dependencies**: Verify `requirements.txt` is correct

**View error details:**
1. Go to Actions → Failed run
2. Click on the job
3. Read error messages in logs

### Changes Not Committing

**Check write permissions:**
1. Settings → Actions → General
2. Workflow permissions = "Read and write"

## 💡 Advanced Features

### Add Secrets (for APIs)

If you need API keys:

1. Go to Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Add name (e.g., `FACEBOOK_API_KEY`)
4. Add value (your API key)

Use in workflow:
```yaml
- name: Run scraper
  env:
    FACEBOOK_API_KEY: ${{ secrets.FACEBOOK_API_KEY }}
  run: python run_scraper.py
```

### Save to Google Drive

Add to workflow:
```yaml
- name: Upload to Google Drive
  uses: adityak74/google-drive-upload-git-action@main
  with:
    credentials: ${{ secrets.GOOGLE_DRIVE_CREDENTIALS }}
    filename: campaign_events.xlsx
    folderId: YOUR_FOLDER_ID
```

### Email Results

Add to workflow:
```yaml
- name: Send email
  uses: dawidd6/action-send-mail@v3
  with:
    server_address: smtp.gmail.com
    server_port: 465
    username: ${{ secrets.EMAIL_USERNAME }}
    password: ${{ secrets.EMAIL_PASSWORD }}
    subject: Daily Campaign Events Update
    to: your-email@example.com
    from: GitHub Actions
    attachments: campaign_events.xlsx
```

## 📈 Best Practices

1. **Test locally first**: Run `python run_scraper.py` before pushing
2. **Monitor initially**: Check daily for the first week
3. **Handle errors gracefully**: The scraper won't crash on individual failures
4. **Respect rate limits**: Built-in delays prevent blocking
5. **Keep it updated**: Pull latest code regularly

## 🆓 GitHub Free Tier Limits

- **2,000 minutes/month** for private repos
- **Unlimited** for public repos
- This scraper uses ~2-3 minutes per run
- 30 days × 1 run/day = ~60-90 minutes/month ✓

## 📝 Example Repository Structure

```
maine-campaign-events/
├── .github/
│   └── workflows/
│       └── scraper.yml          # Automation config
├── campaign_scraper.py           # Main scraper
├── test_campaign_scraper.py      # Unit tests
├── run_scraper.py                # CLI runner
├── schedule_scraper.py           # Local scheduler
├── requirements.txt              # Dependencies
├── README.md                     # Documentation
├── .gitignore                    # Git ignore rules
└── campaign_events.xlsx          # Output (auto-updated)
```

## 🎯 Success Checklist

- [ ] Repository created on GitHub
- [ ] All files uploaded
- [ ] GitHub Actions enabled
- [ ] Workflow permissions set to "Read and write"
- [ ] Test run completed successfully
- [ ] `campaign_events.xlsx` appears in repository
- [ ] Notifications configured (optional)

## 🔗 Useful Links

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Cron Schedule Helper](https://crontab.guru/)
- [YAML Syntax Checker](https://www.yamllint.com/)
- [GitHub Actions Marketplace](https://github.com/marketplace?type=actions)

---

**Questions?** Check the [README.md](README.md) for local setup or create an issue in your repository!
