#!/usr/bin/env bash
# Verify Skills CLI discovery and installs for repository skills and cookbooks.
set -euo pipefail

cd "$(dirname "$0")/.."

skills_cli_version="${SKILLS_CLI_VERSION:-1.5.23}"
source_ref="${1:-$(pwd)}"
tmp_home=$(mktemp -d "${TMPDIR:-/tmp}/majestic-abilities-skills-home.XXXXXX")
tmp_project=$(mktemp -d "${TMPDIR:-/tmp}/majestic-abilities-skills-project.XXXXXX")
trap 'rm -rf "$tmp_home" "$tmp_project"' EXIT

export HOME="$tmp_home"
export npm_config_cache="$tmp_home/npm-cache"
export NO_COLOR=1

list_output=$(npx --yes "skills@${skills_cli_version}" add "$source_ref" --list)
list_file="$tmp_home/skills-list.txt"
printf '%s\n' "$list_output" > "$list_file"
printf '%s\n' "$list_output"

if ! grep -Fq 'Found 184 skills' "$list_file"; then
  echo "FAIL: Skills CLI must discover exactly 184 abilities" >&2
  exit 1
fi

for skill in \
  engineering-workflow \
  benchmark-optimization \
  create-verification-skill \
  statechart \
  scannable \
  session-recall \
  project-wiki \
  daily-project-review \
  video-production \
  ai-search-visibility-foundation \
  seo-operator \
  og-images \
  company-values \
  manual-service-pilot \
  first-customers \
  marketing-plan \
  launch-decision \
  growth-stage-decision \
  plugin-release \
  product-engineering-handoff \
  rails-feature \
  session-handoff \
  sort-hat; do
  if ! grep -Fq "$skill" "$list_file"; then
    echo "FAIL: Skills CLI did not discover $skill" >&2
    exit 1
  fi
done

workflow_skills=(engineering-workflow implementation-planning test-reviewer writing-pr create-verification-skill)
install_skills=(
  plugin-release session-handoff sort-hat
  "${workflow_skills[@]}" statechart
  scannable session-recall daily-project-review video-production
  og-images benchmark-optimization project-wiki
)

(
  cd "$tmp_project"
  # Reproduce a shared project override left behind by an Engineer 5.x install.
  mkdir -p "$tmp_home/legacy/skills/code-review"
  printf '%s\n' '---' 'name: code-review' 'description: Legacy project reviewer.' '---' \
    > "$tmp_home/legacy/skills/code-review/SKILL.md"
  npx --yes "skills@${skills_cli_version}" add "$tmp_home/legacy" \
    --skill code-review --agent claude-code codex --yes >/dev/null
  npx --yes "skills@${skills_cli_version}" add "$source_ref" \
    --skill "${install_skills[@]}" \
    --agent codex claude-code \
    --copy \
    --yes >/dev/null
)

for skill in "${install_skills[@]}"; do
  if [ ! -f "$tmp_project/.agents/skills/$skill/SKILL.md" ]; then
    echo "FAIL: Skills CLI did not install $skill for Codex" >&2
    exit 1
  fi
done

(
  cd "$tmp_project"
  for skill in "${workflow_skills[@]}" code-review; do
    if [ ! -f ".claude/skills/$skill/SKILL.md" ]; then
      echo "FAIL: Skills CLI did not install $skill for Claude Code" >&2
      exit 1
    fi
  done
  for procedure in complexity-review structured-logging multi-agent-architecture; do
    if [ ! -s ".agents/skills/engineering-workflow/references/$procedure.md" ]; then
      echo "FAIL: engineering-workflow is missing $procedure" >&2
      exit 1
    fi
  done

  # Test migration and optional creator removal without disturbing the Codex copies.
  cp skills-lock.json "$tmp_home/before-removal.json"
  for skill in code-review create-verification-skill; do
    npx --yes "skills@${skills_cli_version}" remove "$skill" --agent claude-code --yes >/dev/null
    if [ -e ".claude/skills/$skill" ] || [ -L ".claude/skills/$skill" ] || [ ! -f ".agents/skills/$skill/SKILL.md" ]; then
      echo "FAIL: expected to remove $skill only for Claude Code" >&2
      exit 1
    fi
  done
  cmp "$tmp_home/before-removal.json" skills-lock.json
  echo "OK: installed workflow procedures and preserved other agents during scoped removal"
)

# Check that the optional crop helper ships without requiring ImageMagick here.
sh -n "$tmp_project/.agents/skills/og-images/scripts/preview.sh"

for skill in scannable benchmark-optimization project-wiki; do
  if [ ! -f "$tmp_project/.agents/skills/$skill/agents/openai.yaml" ]; then
    echo "FAIL: Skills CLI did not copy the $skill picker metadata" >&2
    exit 1
  fi
done

# Exercise the installed example, including its expected violation signal.
python3 - "$tmp_project" <<'PY'
import json
from pathlib import Path
import subprocess
import sys

skills = Path(sys.argv[1]) / ".agents/skills"
example = skills / "statechart/references/finite-state-example.py"
for args, expected_exit, states, transitions in [
    ([], 0, 4, 3),
    (["--broken"], 1, 5, 4),
    ([], 0, 4, 3),
]:
    run = subprocess.run([sys.executable, str(example), *args], capture_output=True, text=True)
    assert run.returncode == expected_exit, (run.returncode, run.stderr)
    result = json.loads(run.stdout)
    assert result["complete"] is True
    assert (result["states"], result["transitions"]) == (states, transitions)
    assert result["status"] == ("violated" if args else "passed")
    if args:
        trace = result["shortest_safety_traces"]["PaymentRequiresApproval"]
        assert [step["action"] for step in trace] == ["Start", "Pay request"]
        assert trace[-1]["state"] == {"phase": "paid", "approved": False}
        assert "Violates: PaymentRequiresApproval" in result["mermaid"]
    else:
        assert result["shortest_safety_traces"] == {}
print("OK: installed statechart example, including expected violation")
PY

if [ ! -f "$tmp_project/.agents/skills/engineering-workflow/agents/openai.yaml" ]; then
  echo "FAIL: Skills CLI did not copy the engineering-workflow invocation policy" >&2
  exit 1
fi

(
  cd "$tmp_project"
  npx --yes "skills@${skills_cli_version}" add "$source_ref" \
    --skill rails-feature dhh-rails-style ruby-coder minitest-coder \
      rails-lint rails-code-review test-reviewer implementation-planning \
      company-values manual-service-pilot first-customers marketing-plan \
      icp-definition outbound-prospecting \
      editorial-planning social-content newsletter-editorial growth-experimentation \
    --agent codex \
    --copy \
    --yes
)

for skill in \
  rails-feature \
  dhh-rails-style \
  ruby-coder \
  minitest-coder \
  rails-lint \
  rails-code-review \
  test-reviewer \
  company-values \
  manual-service-pilot \
  first-customers \
  marketing-plan \
  icp-definition \
  outbound-prospecting \
  editorial-planning \
  social-content \
  newsletter-editorial \
  growth-experimentation \
  implementation-planning; do
  if [ ! -f "$tmp_project/.agents/skills/$skill/SKILL.md" ]; then
    echo "FAIL: Skills CLI did not install $skill for Codex" >&2
    exit 1
  fi
done

echo "OK: Skills CLI ${skills_cli_version} discovers 184 abilities and installs cookbook dependencies"
