#!/usr/bin/env bash
set -euo pipefail

# Maintainer dev helper: symlink selected skill packs from this repo into local
# DeepSeek Harness (~/.dsh/skills) and shared Agent Skills (~/.agents/skills)
# directories so edits take effect immediately without copying.

REPO="$(cd "$(dirname "$0")/.." && pwd)"
PACKS="core"
FORCE=0
DESTS=()

usage() {
  cat <<'EOF'
Usage: scripts/link-skills.sh [--pack core|upstream|boundary|notion|all] [--dest DIR ...] [--force]

Defaults:
  --pack  core
  --dest  "${DSH_HOME:-$HOME/.dsh}/skills" and "${DSH_AGENTS_HOME:-$HOME/.agents}/skills"

Examples:
  ./scripts/link-skills.sh
  ./scripts/link-skills.sh --pack core,upstream
  ./scripts/link-skills.sh --pack all
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --pack)
      [[ $# -ge 2 ]] || { echo "error: --pack requires an argument" >&2; exit 2; }
      PACKS="$2"
      shift 2
      ;;
    --dest)
      [[ $# -ge 2 ]] || { echo "error: --dest requires an argument" >&2; exit 2; }
      DESTS+=("$2")
      shift 2
      ;;
    --force)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "error: unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [[ ${#DESTS[@]} -eq 0 ]]; then
  DESTS=("${DSH_HOME:-$HOME/.dsh}/skills" "${DSH_AGENTS_HOME:-$HOME/.agents}/skills")
fi

SELECTED_BUCKETS=()
IFS=',' read -r -a RAW_PACKS <<< "$PACKS"
for p in "${RAW_PACKS[@]}"; do
  case "$p" in
    all)
      SELECTED_BUCKETS=(core upstream boundary notion)
      break
      ;;
    core|upstream|boundary|notion)
      SELECTED_BUCKETS+=("$p")
      ;;
    *)
      echo "error: unknown pack '$p' (expected core, upstream, boundary, notion, or all)" >&2
      exit 2
      ;;
  esac
done

NAMES=()
SRCS=()
for bucket in "${SELECTED_BUCKETS[@]}"; do
  bucket_dir="$REPO/skills/$bucket"
  [[ -d "$bucket_dir" ]] || continue
  while IFS= read -r -d '' skill_md; do
    src="$(dirname "$skill_md")"
    NAMES+=("$(basename "$src")")
    SRCS+=("$src")
  done < <(find "$bucket_dir" -mindepth 2 -maxdepth 2 -name SKILL.md -print0 | sort -z)
done

if [[ ${#NAMES[@]} -eq 0 ]]; then
  echo "error: no skills matched packs: $PACKS" >&2
  exit 1
fi

for DEST in "${DESTS[@]}"; do
  if [[ -L "$DEST" ]]; then
    resolved="$(python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$DEST")"
    case "$resolved" in
      "$REPO"|"$REPO"/*)
        echo "error: $DEST is a symlink into this repo ($resolved)." >&2
        exit 1
        ;;
    esac
  fi

  mkdir -p "$DEST"

  for i in "${!NAMES[@]}"; do
    name="${NAMES[$i]}"
    src="${SRCS[$i]}"
    target="$DEST/$name"

    if [[ -e "$target" && ! -L "$target" ]]; then
      if [[ $FORCE -eq 1 ]]; then
        rm -rf "$target"
      else
        echo "skip $name: non-symlink already exists at $target (re-run with --force to replace)" >&2
        continue
      fi
    fi

    ln -sfn "$src" "$target"
    echo "linked $name -> $src ($DEST)"
  done
done
