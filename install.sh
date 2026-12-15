#!/usr/bin/env bash
set -euo pipefail

# Install github-readme-flow into agent skill directories.
# Usage: ./install.sh [--target /custom/skills/dir] [--dry-run]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILL_NAME="github-readme-flow"
DRY_RUN=0
CUSTOM_TARGET=""

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      CUSTOM_TARGET="$2"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    *)
      echo "Unknown argument: $1" >&2
      exit 1
      ;;
  esac
done

install_to() {
  local dest="$1/$SKILL_NAME"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "[dry-run] Would install $SKILL_NAME -> $dest"
    return
  fi
  mkdir -p "$dest/references" "$dest/scripts"
  cp "$SCRIPT_DIR/SKILL.md" "$dest/SKILL.md"
  cp "$SCRIPT_DIR/versions.json" "$dest/versions.json"
  cp "$SCRIPT_DIR/references/"*.md "$dest/references/"
  cp "$SCRIPT_DIR/scripts/"*.py "$dest/scripts/"
  chmod +x "$dest/scripts/"*.py
  echo "Installed $SKILL_NAME -> $dest"
}

if [[ -n "$CUSTOM_TARGET" ]]; then
  install_to "$CUSTOM_TARGET"
  exit 0
fi

# Default shared skill store + auto-detect common coding agent directories
install_to "$HOME/.agents/skills"

for agent_dir in "$HOME/.claude/skills" "$HOME/.codex/skills"; do
  if [[ -d "$(dirname "$agent_dir")" ]]; then
    install_to "$agent_dir"
  fi
done

echo "Done. Invoke the skill in your agent with: 'Use github-readme-flow to prepare this repo for GitHub.'"
