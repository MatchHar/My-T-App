#!/usr/bin/env bash
# Only a public Apple record may be proposed. Main is never pushed directly.
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."
record=docs/app-store-release.json
repo=${GITHUB_REPOSITORY:?GITHUB_REPOSITORY is required}
test "$repo" = "MatchHar/My-T-App" || { echo "Unexpected repository" >&2; exit 1; }
test "$(git branch --show-current)" = main || { echo "Sync must start from main" >&2; exit 1; }

# Only the public record and four version displays can change.
files=("$record" README.md README.zh-Hans.md README.zh-Hant.md docs/FEATURE_AVAILABILITY.md)
git diff --cached --quiet || { echo "Unexpected staged changes" >&2; exit 1; }
test -z "$(git ls-files --others --exclude-standard)" || { echo "Unexpected untracked files" >&2; exit 1; }
if git diff --quiet; then
  echo "Apple public version is unchanged. No pull request needed."
  exit 0
fi
changes=$(git diff --name-only)
while IFS= read -r path; do
  printf '%s\n' "${files[@]}" | grep -Fqx -- "$path" || { echo "Unexpected file" >&2; exit 1; }
done <<< "$changes"
git diff --check
version=$(python3 -B -c 'import json,sys; sys.path.insert(0,"scripts"); from sync_app_store_release import version_parts; v=json.load(open(sys.argv[1]))["version"]; version_parts(v); print(v)' "$record")
base=$(git rev-parse HEAD)
branch="automation/app-store-version-${version}-${base:0:12}"

# No force-push and no reused branch with unrelated content. A rerun reuses
# the already-pushed exact version proposal instead of generating daily PRs.
if git ls-remote --exit-code --heads origin "refs/heads/$branch" >/dev/null 2>&1; then
  git fetch --no-tags origin "$branch"
  candidate=$(git rev-parse FETCH_HEAD)
  test "$(git rev-list --parents -n 1 "$candidate")" = "$candidate $base" || { echo "Unexpected proposal parent" >&2; exit 1; }
  git diff --quiet "$candidate" -- . ":(exclude)$record" || { echo "Unexpected proposal contents" >&2; exit 1; }
  test "$(git ls-tree "$candidate" -- "$record" | cut -d' ' -f1)" = 100644
  git show "$candidate:$record" | python3 -c '
import datetime,json,sys
remote=json.load(sys.stdin)
local=json.load(open(sys.argv[1]))
datetime.datetime.strptime(remote["checked_at"], "%Y-%m-%dT%H:%M:%SZ")
remote["checked_at"]=local["checked_at"]
if remote != local: sys.exit("Proposal differs from Apple lookup")
' "$record"
else
  git switch -c "$branch"
  git config user.name "github-actions[bot]"
  git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
  git add -u -- "${files[@]}"
  git commit -m "docs: sync public App Store version $version"
  candidate=$(git rev-parse HEAD)
  test "$(git diff --name-only "$base" "$candidate")" = "$changes"
  git push origin "HEAD:refs/heads/$branch"
fi

number=$(gh pr list --repo "$repo" --base main --head "$branch" --state open --json number --jq '.[0].number // empty')
if [ -z "$number" ]; then
  gh pr create --repo "$repo" --base main --head "$branch" \
    --title "docs: sync public App Store version $version" \
    --body "Apple's public lookup reports My T $version. This automated proposal updates only the public release record and version fields in the multilingual documentation. The documentation workflow is dispatched on the candidate commit, and the existing required checks must pass before squash merge. No App upload, review or server deployment is performed."
  for delay in 1 2 4 8 16; do
    number=$(gh pr list --repo "$repo" --base main --head "$branch" --state open --json number --jq '.[0].number // empty')
    [ -n "$number" ] && break
    sleep "$delay"
  done
fi
test -n "$number" || { echo "Could not resolve the release-record PR" >&2; exit 1; }
test "$(gh pr view "$number" --repo "$repo" --json headRefOid --jq .headRefOid)" = "$candidate" || { echo "PR head changed" >&2; exit 1; }

# Explicit dispatch is supported even when the previous event used GITHUB_TOKEN.
# docs.yml is read-only and checks the branch head; normal protection still gates merge.
gh workflow run docs.yml --repo "$repo" --ref "$branch"
gh pr merge "$number" --repo "$repo" --auto --squash --match-head-commit "$candidate"
printf 'Public version %s proposed in PR #%s; required checks gate automatic merge.\n' "$version" "$number"
if [ -n "${GITHUB_STEP_SUMMARY:-}" ]; then
  printf 'Public version **%s** proposed in [PR #%s](https://github.com/%s/pull/%s). Required documentation checks must pass before merge.\n' "$version" "$number" "$repo" "$number" >> "$GITHUB_STEP_SUMMARY"
fi
