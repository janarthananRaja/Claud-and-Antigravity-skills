#!/usr/bin/env bash
set -euo pipefail

TARGET_ROOT="${1:-$HOME/.gemini/config}"
REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$TARGET_ROOT/skills" "$TARGET_ROOT/shared"

for skill_dir in "$REPO_ROOT"/skills/*/; do
  name="$(basename "$skill_dir")"
  rm -rf "$TARGET_ROOT/skills/$name"
  cp -R "$skill_dir" "$TARGET_ROOT/skills/$name"
  echo "Installed skill: $name -> $TARGET_ROOT/skills/$name"
done

rm -rf "$TARGET_ROOT/shared/knowledge-engine"
cp -R "$REPO_ROOT/shared/knowledge-engine" "$TARGET_ROOT/shared/knowledge-engine"
echo "Installed shared/knowledge-engine -> $TARGET_ROOT/shared/knowledge-engine"
echo "Done. All skills and shared knowledge-engine are ready."
