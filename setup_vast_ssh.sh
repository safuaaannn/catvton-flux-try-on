#!/bin/bash
# Script to add Vast.ai SSH config entries

set -e

SSH_CONFIG="$HOME/.ssh/config"
BACKUP_CONFIG="$HOME/.ssh/config.backup.$(date +%Y%m%d_%H%M%S)"

echo "🔧 Setting up Vast.ai SSH config for Cursor"

# Backup existing config
if [ -f "$SSH_CONFIG" ]; then
    echo "📋 Backing up existing SSH config..."
    cp "$SSH_CONFIG" "$BACKUP_CONFIG"
    echo "   Backup saved to: $BACKUP_CONFIG"
fi

# Check if entries already exist
if grep -q "vast-ai-direct" "$SSH_CONFIG" 2>/dev/null; then
    echo "⚠️  Vast.ai entries already exist in SSH config"
    read -p "Do you want to add them anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "❌ Aborted. No changes made."
        exit 0
    fi
fi

# Create SSH config if it doesn't exist
if [ ! -f "$SSH_CONFIG" ]; then
    mkdir -p ~/.ssh
    touch "$SSH_CONFIG"
    chmod 600 "$SSH_CONFIG"
fi

# Add Vast.ai entries
echo ""
echo "➕ Adding Vast.ai SSH config entries..."

cat >> "$SSH_CONFIG" << 'EOF'

# Vast.ai Direct Connection (for Cursor IDE)
Host vast-ai-direct
    HostName 64.62.194.202
    Port 18970
    User root
    LocalForward 8080 localhost:8080
    ServerAliveInterval 60
    ServerAliveCountMax 3
    IdentityFile ~/.ssh/id_rsa

# Vast.ai Proxy Connection (for Cursor IDE)
Host vast-ai-proxy
    HostName ssh4.vast.ai
    Port 14715
    User root
    LocalForward 8080 localhost:8080
    ServerAliveInterval 60
    ServerAliveCountMax 3
    IdentityFile ~/.ssh/id_rsa
EOF

echo "✅ SSH config entries added successfully!"
echo ""
echo "📝 Your SSH config now includes:"
echo "   - vast-ai-direct  (Direct connection)"
echo "   - vast-ai-proxy   (Proxy connection)"
echo ""
echo "🚀 To connect in Cursor:"
echo "   1. Press Ctrl+Shift+P"
echo "   2. Type: Remote-SSH: Connect to Host..."
echo "   3. Select: vast-ai-direct or vast-ai-proxy"
echo ""
echo "📖 See VAST_AI_CURSOR_SETUP.md for detailed instructions"


