#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET=""
MODE="symlink"

usage() {
  cat <<EOF
Usage: ./install.sh [--target DIR] [--copy]

Install the unified writing skill hub into your agent skills directory.

Options:
  --target DIR   Install into a specific destination (e.g. ~/.claude/skills/writing)
  --copy         Copy files instead of creating a symlink
  -h, --help     Show this help message
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="$2"
      shift 2
      ;;
    --copy)
      MODE="copy"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage
      exit 1
      ;;
  esac
done

install_to() {
  local dest="$1"
  mkdir -p "$(dirname "$dest")"
  if [[ -L "$dest" || -e "$dest" ]]; then
    echo "Skipping $dest (already exists; remove or move it first to replace)."
    return
  fi
  if [[ "$MODE" == "symlink" ]]; then
    ln -s "$REPO_DIR" "$dest"
    echo "Linked $dest -> $REPO_DIR"
  else
    cp -r "$REPO_DIR" "$dest"
    rm -rf "$dest/.git"
    echo "Copied to $dest"
  fi
}

if [[ -n "$TARGET" ]]; then
  install_to "$TARGET"
  exit 0
fi

installed=0
for parent in "$HOME/.claude/skills" "$HOME/.agents/skills" "$HOME/.gemini/config/skills"; do
  if [[ -d "$parent" ]]; then
    install_to "$parent/writing"
    installed=1
  fi
done

if [[ "$installed" -eq 0 ]]; then
  install_to "$HOME/.claude/skills/writing"
fi
