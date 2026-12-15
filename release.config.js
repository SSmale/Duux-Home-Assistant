// semantic-release config. Only master/main (and maintenance branches) commit
// CHANGELOG.md and manifest.json back to git. Prereleases (alpha, beta, pre-*)
// keep their tag and GitHub prerelease, but the version is stamped only into
// the built duux.zip, so pre-* PRs never conflict with master.
const branches = [
  "+([0-9])?(.{+([0-9]),x}).x",
  "master",
  "main",
  { name: "beta", prerelease: true },
  { name: "alpha", prerelease: true },
  { name: "pre-*", prerelease: true },
];

const MANIFEST = "custom_components/duux/manifest.json";

const currentBranch = () =>
  process.env.GITHUB_REF_NAME ||
  process.env.BRANCH_NAME ||
  require("child_process")
    .execSync("git rev-parse --abbrev-ref HEAD")
    .toString()
    .trim();

const isPrerelease = /^(alpha|beta|pre-.*)$/.test(currentBranch());

// Build duux.zip with the release version stamped into its manifest.json,
// without touching the working tree's manifest.json.
const zipCmd = () =>
  [
    "rm -rf .release-build duux.zip",
    "mkdir .release-build",
    `cp -R custom_components/duux/. .release-build/`,
    `jq '.version="\${nextRelease.version}"' ${MANIFEST} > .release-build/manifest.json`,
    "(cd .release-build && zip -qr ../duux.zip .)",
    "rm -rf .release-build",
  ].join(" && ");

const prepareCmd = isPrerelease
  ? zipCmd()
  : [
      'node scripts/update-changelog.js "${nextRelease.notes}"',
      `jq '.version="\${nextRelease.version}"' ${MANIFEST} > tmp.json && mv tmp.json ${MANIFEST}`,
      zipCmd(),
    ].join(" && ");

const gitPlugin = [
  "@semantic-release/git",
  { assets: ["CHANGELOG.md", MANIFEST] },
];

module.exports = {
  branches,
  tagFormat: "v${version}",
  plugins: [
    ["@semantic-release/commit-analyzer", { preset: "conventionalcommits" }],
    [
      "@semantic-release/release-notes-generator",
      {
        preset: "conventionalcommits",
        presetConfig: {
          types: [
            { section: "Added", type: "feat" },
            { section: "Fixed", type: "fix" },
            { section: "Fixed", type: "perf" },
            { hidden: true, type: "refactor" },
            { hidden: true, type: "chore" },
            { hidden: true, type: "docs" },
            { hidden: true, type: "test" },
            { hidden: true, type: "ci" },
          ],
        },
      },
    ],
    ["@semantic-release/exec", { prepareCmd }],
    ...(isPrerelease ? [] : [gitPlugin]),
    ["@semantic-release/github", { assets: [{ path: "duux.zip", label: "duux.zip" }] }],
  ],
};
