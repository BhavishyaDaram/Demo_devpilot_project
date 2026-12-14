#!/usr/bin/env bash
# Usage: ./push.sh https://github.com/YOUR-NAME/devpilot-demo.git
# Pushes the demo files to an EMPTY GitHub repository you created (no README / .gitignore / license).
set -euo pipefail
[ $# -eq 1 ] || { echo "Usage: ./push.sh https://github.com/YOUR-NAME/devpilot-demo.git"; exit 1; }
cd "$(dirname "$0")/devpilot-demo"
[ -d .git ] && { echo "devpilot-demo is already a git repository; nothing to do."; exit 1; }
git init -q -b main
git add -A
git commit -q -m "Initial commit: tiny shop library with a validation bug"
git remote add origin "$1"
git push -u origin main
echo "Done. Now create the issue from ISSUE.md (it will be issue #1)."
