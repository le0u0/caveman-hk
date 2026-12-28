#!/usr/bin/env bash
set -euo pipefail

REPO="le0u0/caveman-hk"
REF="${CAVEMAN_HK_REF:-main}"
TARGET="${1:-auto}"

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

echo "Downloading ${REPO} (${REF})..."
curl -fsSL "https://github.com/${REPO}/archive/refs/heads/${REF}.tar.gz" | tar -xz -C "$TMP_DIR"
SRC="$TMP_DIR/caveman-hk-${REF}"

VERSION="unknown"
if [ -f "$SRC/version.txt" ]; then
  VERSION="$(tr -d '[:space:]' < "$SRC/version.txt")"
fi

install_agy() {
  local dest="$HOME/.gemini/config/plugins/caveman-hk"
  rm -rf "$dest"
  mkdir -p "$dest/skills"
  cp "$SRC/plugin.json" "$SRC/version.txt" "$SRC/LICENSE" "$SRC/README.md" "$dest/"
  cp -R "$SRC/skills/caveman-hk" "$dest/skills/caveman-hk"
  echo "Installed Antigravity plugin -> $dest (v$VERSION)"
}

install_claude() {
  local dest="$HOME/.claude/skills/caveman-hk"
  rm -rf "$dest"
  mkdir -p "$HOME/.claude/skills"
  cp -R "$SRC/skills/caveman-hk" "$dest"
  cp "$SRC/version.txt" "$dest/version.txt"
  echo "Installed Claude Code skill -> $dest (v$VERSION)"
}

install_codex() {
  local dest="$HOME/.codex/skills/caveman-hk"
  rm -rf "$dest"
  mkdir -p "$HOME/.codex/skills"
  cp -R "$SRC/skills/caveman-hk" "$dest"
  cp "$SRC/version.txt" "$dest/version.txt"
  echo "Installed Codex skill -> $dest (v$VERSION)"
}

INSTALLED=0
case "$TARGET" in
  agy)
    install_agy; INSTALLED=1 ;;
  claude)
    install_claude; INSTALLED=1 ;;
  codex)
    install_codex; INSTALLED=1 ;;
  all)
    install_agy; install_claude; install_codex; INSTALLED=1 ;;
  auto)
    if [ -d "$HOME/.gemini" ]; then install_agy; INSTALLED=1; fi
    if [ -d "$HOME/.claude" ]; then install_claude; INSTALLED=1; fi
    if [ -d "$HOME/.codex" ]; then install_codex; INSTALLED=1; fi
    if [ "$INSTALLED" -eq 0 ]; then
      echo "No ~/.gemini, ~/.claude, or ~/.codex found. Run with: agy | claude | codex | all" >&2
      exit 1
    fi
    ;;
  *)
    echo "Usage: install.sh [auto|agy|claude|codex|all]" >&2
    exit 1
    ;;
esac

echo "Done (v$VERSION)."
