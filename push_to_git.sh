#!/bin/bash
# Script to push all code to Git

set -e

echo "🚀 Git Push Helper for CatVTON-FLUX"
echo "===================================="
echo ""

# Check if we're in a git repository
if [ ! -d .git ]; then
    echo "❌ Error: Not a git repository!"
    echo "Initialize with: git init"
    exit 1
fi

# Show current status
echo "📊 Current Git Status:"
echo "----------------------"
git status --short
echo ""

# Ask for confirmation
read -p "Do you want to add all changes and commit? (y/n) " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "❌ Cancelled."
    exit 0
fi

# Add all files
echo ""
echo "📦 Adding files to Git..."
git add .

# Show what will be committed
echo ""
echo "📝 Files to be committed:"
echo "------------------------"
git status --short
echo ""

# Ask for commit message
echo "💬 Enter commit message (or press Enter for default):"
read -r commit_msg

if [ -z "$commit_msg" ]; then
    commit_msg="Add Triton Server support and update to CLI-only

- Add Triton Server model repository and configuration
- Remove Gradio dependencies and convert to CLI
- Add setup scripts and documentation
- Update requirements.txt with compatible versions
- Remove unused files (app.py, tryoff scripts, etc.)
- Add comprehensive documentation (SETUP.md, TRITON_SETUP.md)"
fi

# Commit
echo ""
echo "💾 Committing changes..."
git commit -m "$commit_msg"

# Check if remote exists
echo ""
if git remote | grep -q "^origin$"; then
    echo "✅ Remote 'origin' found"
    git remote -v
    echo ""
    read -p "Push to origin? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo ""
        echo "🚀 Pushing to remote..."
        git push origin main 2>/dev/null || git push origin master 2>/dev/null || {
            echo ""
            echo "⚠️  Could not push. You may need to:"
            echo "   1. Set upstream: git push -u origin main"
            echo "   2. Or check your remote: git remote -v"
        }
    fi
else
    echo "⚠️  No remote 'origin' configured"
    echo ""
    echo "To add a remote repository:"
    echo "  git remote add origin <your-repo-url>"
    echo ""
    echo "Then push with:"
    echo "  git push -u origin main"
fi

echo ""
echo "✅ Done!"
echo ""
echo "📚 Next steps:"
echo "   - If remote not set: git remote add origin <url>"
echo "   - To push: git push origin main"
echo "   - See GIT_PUSH_GUIDE.md for detailed instructions"

