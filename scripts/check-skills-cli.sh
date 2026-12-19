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

if ! grep -Fq 'Found 190 skills' "$list_file"; then
  echo "FAIL: Skills CLI must discover exactly 190 abilities" >&2
  exit 1
fi

for skill in \
  engineering-workflow \
  create-verification-skill \
  maintain-verification-skill \
  statechart \
  codebase-investigation \
  technical-writing \
  scannable \
  session-recall \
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

(
  cd "$tmp_project"
  npx --yes "skills@${skills_cli_version}" add "$source_ref" \
    --skill plugin-release session-handoff sort-hat \
      engineering-workflow code-review implementation-planning test-reviewer writing-pr \
      create-verification-skill maintain-verification-skill statechart \
      codebase-investigation technical-writing scannable session-recall daily-project-review video-production \
      og-images \
    --agent codex \
    --copy \
    --yes >/dev/null
)

for skill in plugin-release session-handoff sort-hat \
  engineering-workflow code-review implementation-planning test-reviewer writing-pr \
  create-verification-skill maintain-verification-skill statechart \
  codebase-investigation technical-writing scannable session-recall daily-project-review video-production \
  og-images; do
  if [ ! -f "$tmp_project/.agents/skills/$skill/SKILL.md" ]; then
    echo "FAIL: Skills CLI did not install $skill for Codex" >&2
    exit 1
  fi
done

# Check that the optional crop helper ships without requiring ImageMagick here.
sh -n "$tmp_project/.agents/skills/og-images/scripts/preview.sh"

if [ ! -f "$tmp_project/.agents/skills/scannable/agents/openai.yaml" ]; then
  echo "FAIL: Skills CLI did not copy the scannable picker metadata" >&2
  exit 1
fi

# Exercise the installed example, including its expected violation signal.
python3 - "$tmp_project" <<'PY'
import json
from pathlib import Path
import subprocess
import sys

skills = Path(sys.argv[1]) / ".agents/skills"
assert (skills / "create-verification-skill/references/formal-verification.md").is_file()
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
print("OK: installed formal reference and statechart example, including expected violation")
PY

if [ ! -f "$tmp_project/.agents/skills/engineering-workflow/agents/openai.yaml" ]; then
  echo "FAIL: Skills CLI did not copy the engineering-workflow invocation policy" >&2
  exit 1
fi

(
  cd "$tmp_project"
  cleanup_helper="$tmp_project/.agents/skills/create-verification-skill/scripts/cleanup_project_creator.py"
  python3 "$cleanup_helper" --project-root "$tmp_project" \
    --skill-dir "$tmp_project/.agents/skills/create-verification-skill" --dry-run
  python3 "$cleanup_helper" --project-root "$tmp_project" \
    --skill-dir "$tmp_project/.agents/skills/create-verification-skill"
  npx --yes "skills@${skills_cli_version}" list --agent codex > "$tmp_home/installed-after-cleanup.txt"
)

if grep -Fq './.agents/skills/create-verification-skill' "$tmp_home/installed-after-cleanup.txt"; then
  echo "FAIL: Skills CLI still discovers the removed project creator"
  cat "$tmp_home/installed-after-cleanup.txt"
  exit 1
fi
for skill in engineering-workflow codebase-investigation implementation-planning \
  code-review test-reviewer writing-pr maintain-verification-skill technical-writing; do
  if ! grep -Fq "./.agents/skills/$skill" "$tmp_home/installed-after-cleanup.txt"; then
    echo "FAIL: Skills CLI lost runtime skill $skill after creator cleanup"
    exit 1
  fi
done

(
  cd "$tmp_project"
  npx --yes "skills@${skills_cli_version}" add "$source_ref" \
    --skill rails-feature dhh-rails-style ruby-coder minitest-coder \
      rails-lint rails-code-review test-reviewer implementation-planning \
      company-values manual-service-pilot first-customers marketing-plan \
      icp-definition go-to-market-motion outbound-prospecting pricing-strategy \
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
  go-to-market-motion \
  outbound-prospecting \
  pricing-strategy \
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

echo "OK: Skills CLI ${skills_cli_version} discovers 190 abilities, installs cookbook dependencies, and retains engineering-workflow runtime skills after creator cleanup"
