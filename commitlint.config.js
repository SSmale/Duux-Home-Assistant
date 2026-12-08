export default {
  extends: ['@commitlint/config-conventional'],

  ignores: [(commit) => /\[(ci skip|skip ci)\]/i.test(commit)],
};
