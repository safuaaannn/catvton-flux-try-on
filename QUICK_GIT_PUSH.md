# Quick Git Push - 3 Commands

## 🚀 Fastest Way to Push Everything

Just run these 3 commands:

```bash
# 1. Add all files
git add .

# 2. Commit with message
git commit -m "Add Triton Server support and CLI improvements"

# 3. Push to remote
git push origin main
```

## 📋 Complete Step-by-Step

### Step 1: Review What Will Be Committed
```bash
git status
```

### Step 2: Add All Files
```bash
git add .
```

### Step 3: Commit
```bash
git commit -m "Add Triton Server support and CLI improvements"
```

### Step 4: Push
```bash
git push origin main
```

## 🔧 If Remote Not Set

If you get "no upstream branch" error:

```bash
# Add remote (replace with your repo URL)
git remote add origin https://github.com/yourusername/catvton-flux-try-on.git

# Then push
git push -u origin main
```

## 🎯 Using the Helper Script

Or use the automated script:

```bash
./push_to_git.sh
```

This will:
- ✅ Show what will be committed
- ✅ Ask for confirmation
- ✅ Add all files
- ✅ Commit with message
- ✅ Push to remote

## ⚠️ Important Notes

1. **HuggingFace Token**: Removed from code files for security
   - Set it as environment variable: `export HUGGINGFACE_TOKEN="your_token"`

2. **What Gets Pushed**:
   - ✅ All code files
   - ✅ Documentation
   - ✅ Configuration files
   - ✅ Model repository structure
   - ❌ Generated images (ignored)
   - ❌ Secrets (ignored)

3. **First Time?**
   ```bash
   git push -u origin main
   ```

## 🐛 Troubleshooting

**"Permission denied"**
- Use SSH instead: `git remote set-url origin git@github.com:user/repo.git`
- Or use GitHub Personal Access Token for HTTPS

**"Branch is behind"**
```bash
git pull origin main
# Resolve conflicts if any
git push origin main
```

**"Large file" warning**
- Large files should be in `.gitignore`
- If needed, use Git LFS for large model files

