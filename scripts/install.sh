#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
TARGET=""
STACKS=""
PACKAGES=""

usage() {
  cat <<'EOF'
Install IT Workflow into a project.

Usage:
  scripts/install.sh <project-dir> [--stacks java-spring,react-ts,nestjs,nextjs] [--packages playwright]
EOF
}

copy_skill() {
  local src="$1"
  local name
  name="$(basename "$src")"
  mkdir -p "$TARGET/.agents/skills" "$TARGET/.cursor/skills"
  rm -rf "$TARGET/.agents/skills/$name" "$TARGET/.cursor/skills/$name"
  cp -R "$src" "$TARGET/.agents/skills/$name"
  cp -R "$src" "$TARGET/.cursor/skills/$name"
}

merge_partial() {
  local partial="$1"
  python3 - "$TARGET/.workflow/project.json" "$partial" <<'PY'
import json, sys
project_path, partial_path = sys.argv[1], sys.argv[2]
with open(project_path, encoding="utf-8") as fh:
    project = json.load(fh)
with open(partial_path, encoding="utf-8") as fh:
    partial = json.load(fh)

def merge(dst, src):
    for key, value in src.items():
        if isinstance(value, dict) and isinstance(dst.get(key), dict):
            merge(dst[key], value)
        elif isinstance(value, list) and isinstance(dst.get(key), list):
            for item in value:
                if item not in dst[key]:
                    dst[key].append(item)
        else:
            if key not in dst or dst[key] in ("", [], {}, None):
                dst[key] = value
            elif key in {"stacks", "packages"}:
                dst[key] = value if not dst[key] else dst[key]
    return dst

merge(project, partial)
with open(project_path, "w", encoding="utf-8") as fh:
    json.dump(project, fh, indent=2)
    fh.write("\n")
PY
}

if [[ $# -lt 1 ]]; then
  usage
  exit 1
fi

while [[ $# -gt 0 ]]; do
  case "$1" in
    --stacks)
      STACKS="${2:-}"
      shift 2
      ;;
    --packages)
      PACKAGES="${2:-}"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      if [[ -z "$TARGET" ]]; then
        TARGET="$1"
        shift
      else
        echo "Unknown argument: $1" >&2
        usage
        exit 1
      fi
      ;;
  esac
done

if [[ -z "$TARGET" ]]; then
  usage
  exit 1
fi

mkdir -p "$TARGET"
TARGET="$(cd "$TARGET" && pwd)"

python3 "$ROOT/scripts/build-adapters.py" >/dev/null

mkdir -p \
  "$TARGET/.workflow/work" \
  "$TARGET/.agents/skills" \
  "$TARGET/.cursor/skills" \
  "$TARGET/.cursor/rules" \
  "$TARGET/.github"

for skill_dir in "$ROOT"/skills/*; do
  [[ -f "$skill_dir/SKILL.md" ]] || continue
  copy_skill "$skill_dir"
done

if [[ -n "$STACKS" ]]; then
  IFS=',' read -r -a stack_list <<< "$STACKS"
  for stack in "${stack_list[@]}"; do
    stack_dir="$ROOT/stacks/$stack"
    if [[ ! -d "$stack_dir" ]]; then
      echo "Unknown stack: $stack" >&2
      exit 1
    fi
    for skill_dir in "$stack_dir"/skills/*; do
      [[ -f "$skill_dir/SKILL.md" ]] || continue
      copy_skill "$skill_dir"
    done
  done
fi

if [[ -n "$PACKAGES" ]]; then
  IFS=',' read -r -a package_list <<< "$PACKAGES"
  for package in "${package_list[@]}"; do
    package_dir="$ROOT/packages/$package"
    if [[ ! -d "$package_dir" ]]; then
      echo "Unknown package: $package" >&2
      exit 1
    fi
    for skill_dir in "$package_dir"/skills/*; do
      [[ -f "$skill_dir/SKILL.md" ]] || continue
      copy_skill "$skill_dir"
    done
  done
fi

if [[ ! -f "$TARGET/.workflow/project.json" ]]; then
  cp "$ROOT/templates/project.json" "$TARGET/.workflow/project.json"
fi

if [[ -n "$STACKS" ]]; then
  IFS=',' read -r -a stack_list <<< "$STACKS"
  for stack in "${stack_list[@]}"; do
    merge_partial "$ROOT/stacks/$stack/project.partial.json"
  done
  python3 - "$TARGET/.workflow/project.json" "$STACKS" <<'PY'
import json, sys
path, stacks = sys.argv[1], [item for item in sys.argv[2].split(",") if item]
with open(path, encoding="utf-8") as fh:
    project = json.load(fh)
current = project.setdefault("stacks", [])
for item in stacks:
    if item not in current:
        current.append(item)
with open(path, "w", encoding="utf-8") as fh:
    json.dump(project, fh, indent=2)
    fh.write("\n")
PY
fi

if [[ -n "$PACKAGES" ]]; then
  python3 - "$TARGET/.workflow/project.json" "$PACKAGES" <<'PY'
import json, sys
path, packages = sys.argv[1], [item for item in sys.argv[2].split(",") if item]
with open(path, encoding="utf-8") as fh:
    project = json.load(fh)
current = project.setdefault("packages", [])
for item in packages:
    if item not in current:
        current.append(item)
with open(path, "w", encoding="utf-8") as fh:
    json.dump(project, fh, indent=2)
    fh.write("\n")
PY
fi

if [[ ! -f "$TARGET/AGENTS.md" ]] || grep -q "This project uses the IT Workflow pack." "$TARGET/AGENTS.md"; then
  cp "$ROOT/templates/AGENTS.md" "$TARGET/AGENTS.md"
else
  echo "Kept existing AGENTS.md"
fi

cp "$ROOT/adapters/cursor/rules/workflow-gates.mdc" "$TARGET/.cursor/rules/workflow-gates.mdc"
cp "$ROOT/adapters/cursor/rules/coding-standards.mdc" "$TARGET/.cursor/rules/coding-standards.mdc"
mkdir -p "$TARGET/.workflow"
cp "$ROOT/rules/coding-standards.md" "$TARGET/.workflow/coding-standards.md"

if [[ ! -f "$TARGET/.github/copilot-instructions.md" ]] || grep -q "Follow the repository \`AGENTS.md\`" "$TARGET/.github/copilot-instructions.md"; then
  cp "$ROOT/adapters/copilot/copilot-instructions.md" "$TARGET/.github/copilot-instructions.md"
else
  echo "Kept existing .github/copilot-instructions.md"
fi

echo "Installed IT Workflow into $TARGET"
echo "Edit .workflow/project.json with this repo's commands, stacks, and PR base."
