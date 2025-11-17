# How to Push Updated Code to GitHub

## 🚀 Quick Push (3 Commands)

Whenever you make changes and want to push them:

```bash
# 1. Add all changes
git add .

# 2. Commit with a message
git commit -m "Your update description here"

# 3. Push to GitHub
git push origin main
```

## 📋 Step-by-Step Guide

### Step 1: Check What Changed

```bash
git status
```

This shows:
- Modified files (M)
- New files (??)
- Deleted files (D)

### Step 2: Add Changes

**Add all changes:**
```bash
git add .
```

**Or add specific files:**
```bash
git add filename.py
git add folder/
```

### Step 3: Commit

```bash
git commit -m "Description of your changes"
```

**Good commit messages:**
- `"Fix bug in image processing"`
- `"Add new feature for batch processing"`
- `"Update documentation"`
- `"Improve error handling"`

### Step 4: Push

```bash
git push origin main
```

## 🎯 Complete Example

```bash
# Make your code changes...

# Check what changed
git status

# Add all changes
git add .

# Commit
git commit -m "Add new feature for batch processing"

# Push
git push origin main
```

## 🔧 If You Get Errors

### "Your branch is behind"
```bash
# Pull latest changes first
git pull origin main

# Resolve any conflicts, then push
git push origin main
```

### "Permission denied"
- Your GitHub token might have expired
- Get a new token from: https://github.com/settings/tokens
- Update remote: `git remote set-url origin https://safuaaannn:NEW_TOKEN@github.com/safuaaannn/catvton-flux-try-on.git`

### "Nothing to commit"
- All changes are already committed
- Check: `git status`

## 📝 Best Practices

1. **Commit often** - Small, frequent commits are better
2. **Write clear messages** - Describe what changed and why
3. **Test before pushing** - Make sure code works
4. **Don't commit secrets** - Keep tokens out of code

## 🎯 Quick Reference

```bash
# See changes
git status

# Add changes
git add .

# Commit
git commit -m "Your message"

# Push
git push origin main
```

That's it! Simple and easy. 🚀


