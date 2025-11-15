#!/bin/bash
# Check HuggingFace token and repository access

TOKEN="YOUR_HUGGINGFACE_TOKEN"
REPO="xiaozaa/catvton-flux-try-on"

echo "🔍 Checking HuggingFace Token and Repository Access"
echo "===================================================="
echo ""

# Check token validity
echo "1. Testing token validity..."
RESPONSE=$(curl -s -H "Authorization: Bearer $TOKEN" https://huggingface.co/api/whoami)
echo "$RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$RESPONSE"
echo ""

# Check repository access
echo "2. Checking repository access..."
REPO_RESPONSE=$(curl -s -H "Authorization: Bearer $TOKEN" "https://huggingface.co/api/repos/show/$REPO")
echo "$REPO_RESPONSE" | python3 -m json.tool 2>/dev/null || echo "$REPO_RESPONSE"
echo ""

# Check if token has write access
echo "3. Testing write access..."
WRITE_TEST=$(curl -s -X GET -H "Authorization: Bearer $TOKEN" "https://huggingface.co/api/repos/show/$REPO")
if echo "$WRITE_TEST" | grep -q "error"; then
    echo "❌ Cannot access repository - check token permissions"
else
    echo "✅ Can access repository"
fi
echo ""

echo "📝 Recommendations:"
echo "------------------"
echo "1. Verify token has 'Write' permission at: https://huggingface.co/settings/tokens"
echo "2. Make sure you're a collaborator on: $REPO"
echo "3. Check if the repository exists and is accessible"
echo "4. Try creating a new token with Write access specifically for this repo"

