#!/usr/bin/env bash
set -Eeuo pipefail

PROJECT_DIR="$HOME/Desktop/CLOUD"
BACKUP_DIR="$HOME/CLOUD-auto-backup"
BRANCH="auto-backup"
LOG="$HOME/cloud-auto-backup.log"

exec >> "$LOG" 2>&1
echo "[$(date)] Starting backup"

# Verify project and GitHub remote.
git -C "$PROJECT_DIR" rev-parse --show-toplevel >/dev/null
REMOTE="$(git -C "$PROJECT_DIR" remote get-url origin)"

# Refuse to upload common secret files.
if find "$PROJECT_DIR" -path "$PROJECT_DIR/.git" -prune -o \
  \( -name '.env' -o -name '.env.*' -o -name '*.pem' \
     -o -name '*.key' -o -name 'id_rsa' -o -name 'id_ed25519' \) \
  -type f -print -quit | grep -q .; then
  echo "STOPPED: Potential secret file found. Review it before backing up."
  exit 1
fi

# Create a separate clone so your working branch is never switched.
if [ ! -d "$BACKUP_DIR/.git" ]; then
  git clone "$REMOTE" "$BACKUP_DIR"
fi

git -C "$BACKUP_DIR" remote set-url origin "$REMOTE"
git -C "$BACKUP_DIR" fetch origin

# Check out or create the dedicated backup branch.
if git -C "$BACKUP_DIR" ls-remote --exit-code --heads origin "$BRANCH" >/dev/null 2>&1; then
  git -C "$BACKUP_DIR" checkout -B "$BRANCH" "origin/$BRANCH"
else
  git -C "$BACKUP_DIR" checkout --orphan "$BRANCH"
  git -C "$BACKUP_DIR" rm -rf . >/dev/null 2>&1 || true
fi

# Synchronize project files, excluding Git internals and common local files.
rsync -a --delete \
  --exclude='.git/' \
  --exclude='.env' \
  --exclude='.env.*' \
  --exclude='*.pem' \
  --exclude='*.key' \
  --exclude='id_rsa' \
  --exclude='id_ed25519' \
  --exclude='__pycache__/' \
  --exclude='.venv/' \
  --exclude='venv/' \
  --exclude='node_modules/' \
  --exclude='.pytest_cache/' \
  --exclude='*.pyc' \
  --exclude='.DS_Store' \
  "$PROJECT_DIR/" "$BACKUP_DIR/"

git -C "$BACKUP_DIR" add -A

if git -C "$BACKUP_DIR" diff --cached --quiet; then
  echo "No changes to back up."
  exit 0
fi

git -C "$BACKUP_DIR" \
  -c user.name="Cloud Auto Backup" \
  -c user.email="cloud-backup@localhost" \
  commit -m "Automatic backup $(date '+%Y-%m-%d %H:%M:%S')"

git -C "$BACKUP_DIR" push origin "$BRANCH"
echo "[$(date)] Backup completed successfully"
