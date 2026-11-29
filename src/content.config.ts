import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { harnessPreviewEnabled, harnessPreviewSource } from './lib/harness-preview.mjs';

export const collections = {
	harnessDraft: defineCollection({
		// Public review snapshots load only on the selected preview branch.
		loader: harnessPreviewEnabled()
			? glob({ base: harnessPreviewSource(), pattern: '**/*.md' })
			: async () => [],
		schema: z.object({}),
	}),
	work: defineCollection({
		// Load Markdown files in the src/content/work directory.
		loader: glob({ base: './src/content/work', pattern: '**/*.md' }),
		schema: z.object({
			title: z.string(),
			description: z.string(),
			publishDate: z.coerce.date(),
			tags: z.array(z.string()),
			img: z.string(),
			img_alt: z.string().optional(),
		}),
	}),
};
