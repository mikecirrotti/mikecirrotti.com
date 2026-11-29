import test from 'node:test';
import assert from 'node:assert/strict';
import { harnessPreviewEnabled, harnessPreviewSource, previewBranch } from '../src/lib/harness-preview.mjs';

test('Cloudflare production and other branches exclude drafts even with a leftover local flag', () => {
  for (const branch of ['main', 'feature/example', '', undefined]) {
    assert.equal(harnessPreviewEnabled({ CF_PAGES: '1', CF_PAGES_BRANCH: branch, HARNESS_DRAFT_PREVIEW: '1' }), false);
  }
});

test('only the selected Cloudflare branch loads the published review snapshots', () => {
  const env = { CF_PAGES: '1', CF_PAGES_BRANCH: previewBranch };
  assert.equal(harnessPreviewEnabled(env), true);
  assert.equal(harnessPreviewSource(env), './preview-content/harness');
});

test('local drafts need explicit opt-in and use the ignored local source', () => {
  assert.equal(harnessPreviewEnabled({}), false);
  assert.equal(harnessPreviewEnabled({ HARNESS_DRAFT_PREVIEW: '1' }), true);
  assert.equal(harnessPreviewSource({}), './.drafts');
});
