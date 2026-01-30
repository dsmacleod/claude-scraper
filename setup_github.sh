#!/bin/bash

# GitHub Setup Script for Campaign Scraper
# This script helps you quickly set up your repository

echo "================================================"
echo "GitHub Campaign Scraper Setup"
echo "================================================"
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install git first:"
    echo "   - macOS: brew install git"
    echo "   - Ubuntu: sudo apt-get install git"
    echo "   - Windows: Download from https://git-scm.com/"
    exit 1
fi

echo "✓ Git is installed"
echo ""

# Get GitHub username
read -p "Enter your GitHub username: " username

# Get repository name
read -p "Enter repository name (default: maine-campaign-events): " reponame
reponame=${reponame:-maine-campaign-events}

echo ""
echo "Setting up repository: https://github.com/$username/$reponame"
echo ""

# Initialize git if not already
if [ ! -d .git ]; then
    echo "Initializing git repository..."
    git init
    echo "✓ Git initialized"
else
    echo "✓ Git already initialized"
fi

# Create .gitignore if it doesn't exist
if [ ! -f .gitignore ]; then
    echo "Creating .gitignore..."
    cat > .gitignore << 'EOF'
__pycache__/
*.py[cod]
.pytest_cache/
.coverage
*.log
.DS_Store
EOF
    echo "✓ .gitignore created"
fi

# Add all files
echo "Adding files to git..."
git add .
echo "✓ Files added"

# Initial commit
echo "Creating initial commit..."
git commit -m "Initial commit: Campaign event scraper with GitHub Actions" 2>/dev/null || echo "Files already committed"
echo "✓ Commit created"

# Set main branch
git branch -M main

# Add remote
remote_url="https://github.com/$username/$reponame.git"
if git remote | grep -q origin; then
    echo "Updating remote URL..."
    git remote set-url origin "$remote_url"
else
    echo "Adding remote..."
    git remote add origin "$remote_url"
fi
echo "✓ Remote configured: $remote_url"

echo ""
echo "================================================"
echo "Next Steps:"
echo "================================================"
echo ""
echo "1. Create the repository on GitHub:"
echo "   → Go to: https://github.com/new"
echo "   → Name: $reponame"
echo "   → Choose Public or Private"
echo "   → DO NOT initialize with README"
echo "   → Click 'Create repository'"
echo ""
echo "2. Push your code:"
echo "   → Run: git push -u origin main"
echo ""
echo "3. Enable GitHub Actions:"
echo "   → Go to: https://github.com/$username/$reponame/actions"
echo "   → Click 'I understand my workflows, go ahead and enable them'"
echo ""
echo "4. Configure workflow permissions:"
echo "   → Go to: https://github.com/$username/$reponame/settings/actions"
echo "   → Select 'Read and write permissions'"
echo "   → Click 'Save'"
echo ""
echo "5. Test the workflow:"
echo "   → Go to: https://github.com/$username/$reponame/actions"
echo "   → Click 'Daily Campaign Event Scraper'"
echo "   → Click 'Run workflow'"
echo ""
echo "📖 For detailed instructions, see GITHUB_SETUP.md"
echo ""
