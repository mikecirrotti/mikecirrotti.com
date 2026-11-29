# Horse and Harness draft preview

The draft routes use the real site shell and a dedicated production-story layout. Their Markdown
comes from an ignored local folder and is never committed to this public repository.

## Prepare and build

Requires Node 24 and the private wiki exports on the local machine.

1. Run `python scripts/prepare-harness-drafts.py /path/to/private-wiki/exports`.
2. Run `HARNESS_DRAFT_PREVIEW=1 npm run build`.
3. Serve the resulting `dist/` locally. The overview is at
   `/work/the-horse-and-the-harness/`; chapter navigation links all five pages.

Normal `npm run build` does not load the draft collection or emit its routes. The build guard
checks that production has none of the five pages and that neither build indexes them from the
homepage, Work, llms.txt, résumé or sitemap. Draft pages carry noindex and omit canonical/og:url
publication claims. These metadata choices are not access control: keep draft builds local or
behind verified authentication.

The preparation script adds illustrative SVG placeholders, not generated images. It preserves
the actual exhibit text. Image generation follows layout review and the private wiki's versioned
prompt plan. To publish later, explicitly replace the draft-only loading approach and revisit
the sitemap exclusion, metadata, discovery and media permissions.

## Validation

- `npm test`
- `npm run build` (production)
- `HARNESS_DRAFT_PREVIEW=1 npm run build` (draft)
- Responsive audit using the repository's skill on the five draft routes, both themes and phone,
  tablet and desktop widths.

A local server does not apply Cloudflare's HTTP headers. External players are not enabled:
the existing content policy blocks frames, and this preview uses timed video links.

## Working state, November 29, 2026

Built against site commit 452134b8e934fbfd15bccad4196be0512ac746aa. Full draft and production builds,
artifact checks and résumé validation pass. The actual production output was checked to omit
draft routes and all public index references. The existing test suite passes with the process
permissions needed by its CLI subprocess check.

Private draft bodies and screenshots remain in the local workspace. No production deployment or
image generation was performed.
