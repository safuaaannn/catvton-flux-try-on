#!/bin/bash
# Setup Git configuration for pushing

set -e

echo "🔧 Git Configuration Setup"
echo "=========================="
echo ""

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed!"
    exit 1
fi

# Get current config
current_name=$(git config user.name || echo "")
current_email=$(git config user.email || echo "")

echo "Current Git Configuration:"
echo "  Name:  ${current_name:-'Not set'}"
echo "  Email: ${current_email:-'Not set'}"
echo ""

# Set username
if [ -z "$current_name" ]; then
    read -p "Enter your Git username (or press Enter for 'safuaaannn'): " git_name
    git_name=${git_name:-safuaaannn}
    git config user.name "$git_name"
    echo "✅ Git username set to: $git_name"
else
    echo "✅ Git username already set: $current_name"
fi

# Set email
if [ -z "$current_email" ]; then
    read -p "Enter your Git email (or press Enter for GitHub no-reply): " git_email
    if [ -z "$git_email" ]; then
        git_email="${git_name:-safuaaannn}@users.noreply.github.com"
    fi
    git config user.email "$git_email"
    echo "✅ Git email set to: $git_email"
else
    echo "✅ Git email already set: $current_email"
fi

# Check remote
echo ""
echo "Remote Repository:"
git remote -v

# Check if HuggingFace token is needed
echo ""
echo "📝 Authentication Requirements:"
echo "-------------------------------"
echo "Your remote is: https://huggingface.co/spaces/xiaozaa/catvton-flux-try-on"
echo ""
echo "To push to HuggingFace, you need:"
echo "  1. HuggingFace account (username: xiaozaa)"
echo "  2. HuggingFace token (read/write access)"
echo ""
echo "Get token from: https://huggingface.co/settings/tokens"
echo ""
read -p "Do you have a HuggingFace token? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    read -p "Enter your HuggingFace token: " hf_token
    if [ ! -z "$hf_token" ]; then
        # Update remote URL with token
        git remote set-url origin "https://xiaozaa:${hf_token}@huggingface.co/spaces/xiaozaa/catvton-flux-try-on"
        echo "✅ Remote URL updated with token"
        echo ""
        echo "⚠️  Note: Token is stored in Git config. For security, consider using:"
        echo "   git credential-store or git credential-cache"
    fi
fi

echo ""
echo "✅ Git setup complete!"
echo ""
echo "📋 Summary:"
echo "  Username: $(git config user.name)"
echo "  Email:    $(git config user.email)"
echo "  Remote:   $(git remote get-url origin)"
echo ""
echo "🚀 Ready to push! Run:"
echo "   git add ."
echo "   git commit -m 'Your message'"
echo "   git push origin main"

