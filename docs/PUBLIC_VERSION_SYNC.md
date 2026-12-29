# Public App Store version synchronization

[Sync public App Store version](../.github/workflows/app-store-version.yml)
checks [Apple’s Canadian listing](https://itunes.apple.com/lookup?id=6780299502&country=ca)
for app 6780299502 at 03:17, 09:17, 15:17 and 21:17 UTC. Apple’s listing and
GitHub scheduling can lag. Run the workflow on main to check on demand.

Only the public documentation repository is checked out. The job reads no
private repositories, device records, signing credentials or App Store Connect
data. It uses the repository-scoped GitHub token. The parser accepts one matching
app, a numeric version and a valid UTC release time. It rejects future dates and
version rollbacks. The product name and links are fixed. Store descriptions and
release notes never become Markdown or executable instructions.

## Generated fields

- [Public release record](app-store-release.json) includes the version, Apple’s
  release time and the time the record changed.
- Three localized READMEs and the three public rows in the
  [feature guide](FEATURE_AVAILABILITY.md) display the same version and date.
  Keep each release marker immediately before its line or table header.
- Historical highlights, videos and changelogs stay attached to the release
  they describe. Editors write new highlights separately.

A repeat lookup with no changes creates no commit. A stale display can be
repaired even if the version record is current. A changed listing goes to a
version-and-base-specific branch. The job checks the changed paths, verifies
an existing candidate before reusing it, creates or reuses a pull request,
and requests a squash merge
pinned to the candidate commit.

## Repository settings and recovery

Keep workflow permissions read-only by default. The sync job alone requests
contents and pull request write permissions. GitHub’s combined option
for creating and approving pull requests is required for creation. The job
never approves its own changes. Enable squash merging and auto-merge. Keep
strict checks for links, public-boundary, language-parity and secrets on main.
The job never pushes to main or bypasses protection.

For bot-created pull requests, GitHub can require approval to start the
read-only pull request checks. A separate maintainer-side verifier compares
the candidate with Apple’s listing and the exact expected documentation
changes before authorizing that run. It does not approve a pull request or
merge code. If the verifier is offline, the proposal waits. A manual
workflow dispatch alone cannot satisfy the required PR checks.

If a run fails, check its log and the candidate PR. Resolve failed checks or
missing permissions and rerun on main. Verify the merged record, then run
again to check the no-change path. GitHub may disable a public schedule
after 60 days without repository activity. Re-enable it in Actions and
dispatch the workflow manually to catch up.

[Workflow permissions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)
· [Schedule behavior](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
· [GitHub token events](https://docs.github.com/en/actions/concepts/security/github_token)
