# Auto-opened PRs for `pre-*` branches

`.github/workflows/open-pre-pr.yml` opens one PR against `master` when a `pre-*` branch is pushed. It skips the push if a PR for the branch is already open (so release-bot pushes and later pushes add no duplicate) or if the branch has no commits ahead of `master` (a fresh `pre-<N>` made by the fork-PR redirect).

## Setup

The workflow creates the PR with a GitHub App installation token ([actions/create-github-app-token](https://github.com/actions/create-github-app-token)), not `GITHUB_TOKEN`. GitHub does not start other workflows from events made with `GITHUB_TOKEN`, so with it Tests, Validate and Commit Lint would not run on the PR. With the App token they do.

1. Create a GitHub App installed on this repository only, with repository permissions Pull requests: read and write and Contents: read.
2. Add the repository secrets `PR_BOT_APP_ID` (the App ID) and `PR_BOT_PRIVATE_KEY` (the App's private key, PEM) under Settings > Secrets and variables > Actions.

The "Allow GitHub Actions to create and approve pull requests" setting is not needed.
