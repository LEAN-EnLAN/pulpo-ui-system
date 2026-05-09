#!/usr/bin/env bash
# pulpo-ui-sync.sh — Safe sync script for pulpo-ui-system
# Usage:
#   ./pulpo-ui-sync.sh              # Pull latest (ff-only, requires clean working tree)
#   ./pulpo-ui-sync.sh --push "msg" # Commit, push, then pull
#
# Safety guarantees:
#   - No force operations
#   - No destructive operations
#   - Requires clean working tree for pull
#   - Explicit message required for push

set -euo pipefail

REPO_DIR="${HOME}/pulpo-ui-system"
BRANCH="main"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

info()  { echo -e "${GREEN}[pulpo-ui-sync]${NC} $*"; }
warn()  { echo -e "${YELLOW}[pulpo-ui-sync]${NC} $*"; }
error() { echo -e "${RED}[pulpo-ui-sync]${NC} $*"; }

# Check we're in the repo
if [ ! -d "${REPO_DIR}/.git" ]; then
    error "Not a git repository: ${REPO_DIR}"
    exit 1
fi

cd "${REPO_DIR}"

# Parse arguments
PUSH=false
PUSH_MSG=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --push)
            PUSH=true
            if [[ -z "${2:-}" ]]; then
                error "--push requires a commit message"
                exit 1
            fi
            PUSH_MSG="$2"
            shift 2
            ;;
        --help|-h)
            echo "Usage: $0 [--push \"commit message\"]"
            echo ""
            echo "Options:"
            echo "  --push \"msg\"   Stage all, commit with message, push, then pull"
            echo "  (no args)       Pull latest from remote (requires clean working tree)"
            exit 0
            ;;
        *)
            error "Unknown argument: $1"
            exit 1
            ;;
    esac
done

# Push flow
if [ "$PUSH" = true ]; then
    info "Staging all changes..."
    git add -A

    info "Checking for changes to commit..."
    if git diff --cached --quiet; then
        warn "No changes to commit. Skipping push."
    else
        info "Committing: ${PUSH_MSG}"
        git commit -m "${PUSH_MSG}"
        info "Pushing to remote..."
        git push origin "${BRANCH}"
        info "Push complete."
    fi
fi

# Pull flow (always runs, after push if applicable)
info "Checking working tree status..."
if ! git diff --quiet || ! git diff --cached --quiet; then
    error "Working tree is not clean. Stash or commit changes before pulling."
    error "Run: git stash --include-untracked"
    error "  or: $0 --push \"your message\""
    exit 1
fi

info "Pulling latest from remote (fast-forward only)..."
git pull --ff-only origin "${BRANCH}"

info "Sync complete. Repository is up to date."
git log --oneline -5
