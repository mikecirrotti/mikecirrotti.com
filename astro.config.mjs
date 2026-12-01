// @ts-check
import { defineConfig } from 'astro/config';
import { readFile, writeFile } from 'node:fs/promises';

import sitemap from '@astrojs/sitemap';

import { placeholderWorkPaths } from './src/lib/placeholder-work.mjs';
import { harnessPreviewEnabled } from './src/lib/harness-preview.mjs';

// Work entries still tagged `Placeholder` are kept out of the sitemap — the site
// shouldn't hand search engines and AI crawlers a list of "Coming soon" pages and
// call them worth indexing. Nothing to clean up when a real case study ships:
// drop the `Placeholder` tag from its frontmatter and it appears here again.
// See src/lib/placeholder-work.mjs.
const excludedPaths = placeholderWorkPaths();

if (excludedPaths.length > 0) {
	console.info(
		`[sitemap] excluding ${excludedPaths.length} unpublished work ${
			excludedPaths.length === 1 ? 'entry' : 'entries'
		} still tagged Placeholder: ${excludedPaths.join(', ')}`,
	);
}

// https://astro.build/config
export default defineConfig({
	// Canonical origin. Required for sitemap URLs, absolute canonical links, and
	// the Sitemap: pointer in public/robots.txt.
	site: 'https://mikecirrotti.com',
	// Preserve HTML-aware whitespace across the Astro 7 compiler migration.
	compressHTML: true,
	integrations: [
		...(harnessPreviewEnabled() ? [{
			name: 'harness-preview-redirects',
			hooks: {
				'astro:build:done': async ({ dir }) => {
					const file = new URL('_redirects', dir);
					let existing = '';
					try { existing = await readFile(file, 'utf8'); }
					catch (error) { if (error.code !== 'ENOENT') throw error; }
					const base = '/work/the-horse-and-the-harness/';
					await writeFile(file, existing + '\n' +
						`${base}introduction/ ${base} 301\n${base}introduction ${base} 301\n`);
				},
			},
		}] : []),
		sitemap({
			filter: (page) => !new URL(page).pathname.startsWith('/work/the-horse-and-the-harness/') && !/^\/404(?:\.html)?\/?$/.test(new URL(page).pathname) && !excludedPaths.some((path) => page.endsWith(path)),
		}),
	],
});
