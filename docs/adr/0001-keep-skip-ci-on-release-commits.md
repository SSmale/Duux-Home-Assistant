# 0001. Keep `[skip ci]` on release commits; fix the squash-merge message instead

- Status: accepted
- Date: 2026-12-09

## Context

Releases are made by semantic-release (`release.config.js`). After each release it
commits the version and changelog as `chore(release): <version> [skip ci]`.
Only `master`/`main` commit back. Prereleases (`alpha`, `beta`, `pre-*`) get a
tag and GitHub prerelease but commit nothing; the version is stamped only into
the `duux.zip` release asset, so `pre-*` PRs do not conflict with master.

Some merges to `master` did not trigger a release. We believe the cause is
GitHub's default squash-merge message, which lists the commits on the branch.
That copies the bot's `[skip ci]` into the squash commit on `master`, so CI and
the release workflow skip it. (Inferred from the setup, not confirmed against a
specific squash commit.)

## Decision

- Leave semantic-release's default message, `[skip ci]` included. The release
  commit only bumps the version and changelog. Without the marker, every
  release would re-run CI and the release workflow.
- Fix the squash message in GitHub, not in the repo: Settings > General >
  Pull Requests > squash merging > default commit message = "Pull request
  title and description" (or title only). Branch commits are then never
  copied in.
- Before merging, check the squash dialog has no `[skip ci]` / `[ci skip]` line.
- `commitlint.config.mjs` keeps ignoring commits tagged `[skip ci]` / `[ci skip]`
  so bot commits pass lint.

## Consequences

- The setting lives in GitHub, not in the repo. If it is reset, the problem
  returns; this ADR is the pointer to why it is set.
- Rejected: overriding the `@semantic-release/git` message to drop `[skip ci]`.
  It treats the symptom and causes extra CI and release runs.
