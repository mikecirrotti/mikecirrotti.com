// Hosted drafts are confined to the explicitly selected Cloudflare branch.
export const previewBranch = 'codex/harness-draft-preview-20261129';
export function harnessPreviewEnabled(env = process.env) {
  if (env.CF_PAGES === '1') return env.CF_PAGES_BRANCH === previewBranch;
  return env.HARNESS_DRAFT_PREVIEW === '1';
}
export function harnessPreviewSource(env = process.env) {
  return env.CF_PAGES === '1' ? './preview-content/harness' : './.drafts';
}
