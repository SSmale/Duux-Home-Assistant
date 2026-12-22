export default {
  extends: ['@commitlint/config-conventional'],

  ignores: [
    (commit) => /\[(ci skip|skip ci)\]/i.test(commit),
    // Fork PRs promoted to pre-* branches keep GitHub's "Title (#123)" subject.
    (commit) => /^[^\n]* \(#\d+\)\s*(\n|$)/.test(commit),
  ],
};
