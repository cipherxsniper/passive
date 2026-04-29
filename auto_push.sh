#!/bin/bash

# =========================================
# 🚀 OMEGA AUTO PUSH SYSTEM
# =========================================

REPO_DIR="$HOME/shorts_autopilot/OMEGA_SHORTS_AI"
BRANCH="main"
MSG="AUTO PUSH: $(date '+%Y-%m-%d %H:%M:%S')"

cd "$REPO_DIR" || exit

echo "📂 Moving into repo..."

# Add all files
git add .

echo "📝 Committing..."
git commit -m "$MSG" || echo "No changes to commit"

echo "🌐 Pushing to GitHub..."
git push origin "$BRANCH"

echo "✅ DONE"
