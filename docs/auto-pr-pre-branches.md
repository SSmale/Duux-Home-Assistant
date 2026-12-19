# Auto-opened PRs for `pre-*` branches

`.github/workflows/open-pre-pr.yml` opens one PR against `master` when a `pre-*` branch is pushed. It skips the push if a PR for the branch is already open (so release-bot pushes and later pushes add no duplicate) or if the branch has no commits ahead of `master` (a fresh `pre-<N>` made by the fork-PR redirect).

## Setup

1. Repository Settings > Actions > General > Workflow permissions: tick **Allow GitHub Actions to create and approve pull requests**. Without it, `gh pr create` fails with a permissions error.

## Trade-off: CI does not run on the auto-opened PR

The workflow uses the default `GITHUB_TOKEN`. GitHub does not start other workflows from events made with that token, so Tests, Validate and Commit Lint do not run on the PR it opens. Pushes to the `pre-*` branch itself still run the push-triggered workflows. To get checks on the PR, push an empty commit or close and reopen the PR.

## Upgrade path: PAT or GitHub App token

To have CI run on the auto-opened PR, create the PR with a token that is not `GITHUB_TOKEN`:

1. Create a fine-grained PAT (or a GitHub App installation token) limited to this repository, with Pull requests: read and write and Contents: read.
2. Add it as the repository secret `PR_BOT_TOKEN` (Settings > Secrets and variables > Actions).
3. In `open-pre-pr.yml`, change `GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}` to `GH_TOKEN: ${{ secrets.PR_BOT_TOKEN }}`.
