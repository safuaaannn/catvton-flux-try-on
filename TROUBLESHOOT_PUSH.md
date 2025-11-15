# Troubleshooting Git Push to HuggingFace

## ❌ Error: "You are not authorized to push to this repo"

This means the authentication failed. Here are solutions:

## 🔍 Check 1: Token Permissions

Your token needs **Write** access:

1. Go to: https://huggingface.co/settings/tokens
2. Check your token `YOUR_HUGGINGFACE_TOKEN`
3. Make sure it has **Write** permission
4. If not, create a new token with Write access

## 🔍 Check 2: Username Mismatch

The remote uses username `xiaozaa`. Make sure:
- This matches your HuggingFace account
- OR the token belongs to an account with access to this repo

**To check your username:**
```bash
# Test token
curl -H "Authorization: Bearer YOUR_HUGGINGFACE_TOKEN" https://huggingface.co/api/whoami
```

**If username is different, update remote:**
```bash
# Replace YOUR_USERNAME with your actual HuggingFace username
git remote set-url origin https://YOUR_USERNAME:YOUR_HUGGINGFACE_TOKEN@huggingface.co/spaces/xiaozaa/catvton-flux-try-on
```

## 🔍 Check 3: Repository Access

Make sure:
- You have write access to `xiaozaa/catvton-flux-try-on`
- The repository exists and you're a collaborator
- Or you own the repository

## ✅ Solution: Use Credential Helper (More Reliable)

This method is more secure and often works better:

```bash
# 1. Set up credential helper
git config credential.helper store

# 2. Remove token from URL
git remote set-url origin https://huggingface.co/spaces/xiaozaa/catvton-flux-try-on

# 3. Try pushing (will prompt for credentials)
git push origin main
# When prompted:
#   Username: xiaozaa (or your HuggingFace username)
#   Password: YOUR_HUGGINGFACE_TOKEN (your token)
```

## ✅ Solution: Use Environment Variable

```bash
# Set token as environment variable
export HF_TOKEN="YOUR_HUGGINGFACE_TOKEN"

# Update remote without token
git remote set-url origin https://huggingface.co/spaces/xiaozaa/catvton-flux-try-on

# Push with token from environment
git push https://xiaozaa:$HF_TOKEN@huggingface.co/spaces/xiaozaa/catvton-flux-try-on main
```

## 🔧 Quick Fix Commands

**If token needs Write access:**
1. Create new token at https://huggingface.co/settings/tokens
2. Make sure it has **Write** permission
3. Update remote: `git remote set-url origin https://xiaozaa:NEW_TOKEN@huggingface.co/spaces/xiaozaa/catvton-flux-try-on`

**If username is wrong:**
```bash
# Find your actual username, then:
git remote set-url origin https://YOUR_USERNAME:YOUR_HUGGINGFACE_TOKEN@huggingface.co/spaces/xiaozaa/catvton-flux-try-on
```

## 📝 Current Status

✅ Files committed locally (ready to push)
❌ Push failed due to authorization

Once authentication is fixed, just run:
```bash
git push origin main
```

