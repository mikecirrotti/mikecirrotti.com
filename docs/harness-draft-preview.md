# Horse and Harness draft preview

For the current state and next-session instructions, start with
[the session handoff](harness-draft-handoff.md). The dated sections below retain the build history.

The six draft pages use the real site shell, shared chapter navigation, theater illustrations,
original project assets and voice auditions.
Their text is published as review snapshots in `preview-content/harness/`, with the owner's
approval for an unlisted Cloudflare preview. Both these source files and the preview URL are
publicly accessible. Unlisted does not mean authenticated.

## Hosted behavior

Only Cloudflare branch `codex/harness-draft-preview-20261129` enables the draft collection.
The build uses Cloudflare's `CF_PAGES` and `CF_PAGES_BRANCH` environment variables.
Cloudflare builds on `main` or any other branch exclude the drafts, even if a local preview flag
was accidentally left set. Keep this branch separate from production.

Start here: `/work/the-horse-and-the-harness/` opens the approved introduction.
Production overview: `/work/the-horse-and-the-harness/overview/`. Shared navigation links all
six pages in reading order. The old `/introduction/` address redirects to Start here only in
preview builds; the production build excludes that redirect along with the draft pages.

The drafts are excluded from the homepage, Work index, llms.txt, résumé and sitemap. They have
noindex metadata and omit canonical/og:url claims. The build guard checks the emitted pages and
indexes rather than relying on the collection configuration alone.

## Local preparation

Requires Node 24 and a local copy of the private wiki exports. The introduction source is
`2026-12-01-harness-build-introduction-draft.md`, exported from the approved private-wiki
`projects/harness-website-introduction-draft.md` page.

1. `python scripts/prepare-harness-drafts.py /path/to/private-wiki/exports`
2. `HARNESS_DRAFT_PREVIEW=1 npm run build`

Local builds read ignored `.drafts/`. Hosted preview builds read only the reviewed snapshots.
Updating the local source does not silently update the public snapshots: review them before copying.

The scene manifest selects reviewed local image assets. Image generation follows the wiki’s
versioned prompt plan; no image-generation calls are needed to reproduce this preview.

## Validation

- `npm test`
- `npm run build`
- `CF_PAGES=1 CF_PAGES_BRANCH=codex/harness-draft-preview-20261129 npm run build`
- `CF_PAGES=1 CF_PAGES_BRANCH=main HARNESS_DRAFT_PREVIEW=1 npm run build`

The last command verifies that production still excludes drafts when the local flag is set.
Check all six routes at phone and desktop widths in both themes.

A local server does not apply Cloudflare's response headers. The existing content policy blocks
frames, so the preview uses timed video links rather than embedded players.

To publish on the main domain later, replace the draft-only loading path deliberately and review
navigation, indexing, metadata and media. The unlisted preview is not production approval.

## Cast-Led Pipeline excerpts

Three responsive SVG diagrams now adapt figures 1, 2 and 4 from the show's Cast-Led Episode
Pipeline: a simplified S1 E4 overview, Sarah's casting/context inputs, and the memory loop.
The memory diagram replaces the wide ASCII flow; the page hierarchy and directory trees remain.
Each diagram labels its source and separates the implementation explanation from the actual
evidence exhibits. The preparation script imports scripts/harness_diagrams.py so regeneration
keeps the diagrams in place. All quoted exhibits were verified unchanged.

Thirteen tests, the preview and production builds, and 30 diagram/theme/width checks pass.
The diagram checks cover 320, 390, 768, 800 and 1440 pixels in both themes, including effective
label size and label bounds. Desktop overview, phone casting and dark phone memory renders
were visually inspected. No image-generation calls were made.

## Alignment with the existing project pages

The draft route reuses the site's `Hero`, `Pill`, `Icon`, `CallToAction` and `ContactCTA`
components inside the existing `BaseLayout`, including its main navigation and footer.
Titles and descriptions explain the podcast and production work without assuming prior familiarity.
The overview retains the project name as its title, following the other Work pages.

A reusable `ProjectNavigation` component adapts the main navigation's rounded links and
selected/hover treatments for the five related pages. Children link back to the parent overview;
the overview links to Work. Previous/next links preserve reading order, with the shared Continue
button and a separate descriptive next-page title so the button fits small screens.

All five pages passed 40 layout/theme checks at 320, 390, 768 and 1440 pixels. Shared Hero
typography was compared with the existing Engram Wiki page, and chapter/Continue links were
exercised. Phone and desktop renders were inspected. Image generation remains deferred.

## First approved illustration — December 1

The green-room image v02 is approved. `preview-content/harness-scenes.json` supplies its
asset paths, responsive sizes, dimensions and alt text to the preparation script. The other
scenes remain placeholders until individually reviewed. The caption explicitly identifies
the scene as an AI-generated theater illustration.

Two WebP sizes are optimized from the exact reviewed JPEG derivative; the PNG master remains
with the provider while its private Drive backup is pending network access. The preview needs
no external media request. Private generation receipts and Drive IDs stay outside this repo.

The build guard and 13 tests pass. The approved image was rendered at 320, 390, 768, 1024 and
1440 pixels in both themes, with image loading, alt text and page overflow checked.

## Approved research and table read — December 1

The scene manifest now also selects dramaturg-research v03 and table-read v01, approved by Mike.
Each uses two local WebP sizes, explicit dimensions, responsive source selection, alt text and
the shared illustration caption. Other scenes remain placeholders. Thirteen tests, hosted preview
and production builds pass. All three approved figures passed 30 image/layout checks across
320, 390, 768, 1024 and 1440 pixels in both themes, with desktop research and dark phone
table-read renders visually inspected.

## Approved booking opener — December 1

The overview now opens with approved ensemble booking v01, retaining the whole ten-character
company. Its caption identifies Monica and the four booked guests and names the other five
recurring guests. A normal View full image link opens the larger local derivative for phone
readers; no automatic crop removes cast members. The made-once character-design placeholder
remains separate. The manifest uses episode-booking for this episode-level scene.

Thirteen tests, preview and production builds pass. Ten image/layout checks cover 320, 390,
768, 1024 and 1440 pixels in both themes, including the full-image response and all ten names.
The phone render was visually inspected.

## Approved Sarah memory scene — December 1

Sarah’s memory v01 replaces its placeholder on Every Episode. Its caption distinguishes the
detailed latest appearance from earlier summaries and retained positions. Two local WebP sizes
provide responsive delivery with dimensions, alt text and the shared AI illustration label.

All five approved review images (booking, research, green room, table read and memory) have
private Drive copies verified by downloading and comparing their bytes. These are review JPEGs;
full-resolution PNG master backup remains pending provider-download access.

Thirteen tests, hosted preview and production builds pass. The memory figure passed ten
image/layout checks across five widths and both themes. Dark phone and light desktop renders
were visually inspected. Production output still excludes all unpublished draft routes.

## Complete still-image journey and placement pass — December 1

Mike authorized sequential generation, delegated selection for the unpublished preview, private
Drive backups and a ceiling of 20 Higgsfield credits. Five generations were quoted at 2 credits
each (10 total): notes v03, character creation v01, technical rehearsal v01 and v02, release v01.
Technical v01 was superseded because inactive portraits repeated the active character.

Nine scene images now replace every illustration placeholder. The four new selections are marked
selected-for-preview in the scene manifest, keeping delegated selection distinct from Mike’s
earlier individual approvals. Each uses local responsive WebP assets, dimensions, meaningful
alt text and the AI-generated theater illustration caption.

Booking remains the overview opener. Character creation sits within Casting and has a distinct
caption about card, sheet and chosen voice. Research, green room, memory and publishing images
follow the relevant section’s opening explanation; Writing the script and Review and revision
provide headings for their scenes. Technical rehearsal appears once, on Machinery; the cloud
diagram page leads with its actual workflow. Existing evidence exhibits remain intact.

The provider-download restriction is resolved. All nine selected full-resolution PNG masters
are backed up privately, with unshared metadata checked and fresh Drive downloads compared
byte-for-byte and by SHA-256. Private receipts, manifests and Drive IDs stay outside this repo.

Thirteen tests pass with the environment permissions needed by subprocess checks. Hosted-preview
and production builds pass. Fifty page/theme/viewport checks verify 90 scene-image renders at
320, 390, 768, 1024 and 1440 pixels, all images loaded with alt text, no illustration placeholders,
no page overflow, section placement and noindex. New scene phone/desktop renders were visually
inspected. Production output excludes unpublished routes and public index references.

## Additional Made Once and Machinery imagery — December 1

A fresh authorization allowed up to 20 Higgsfield credits, sequential generation and private
Drive filing. Four jobs were quoted at 2 credits each, 8 total: voice selection v01 and v02,
blocking rehearsal v01 and pause/resume v01. Voice v02 removes duplicate headphones and an
inverted portrait from v01. Three selected scenes have verified private PNG master backups.

Made Once adds a voice-selection scene after its opening voice-design explanation and an actual
project-asset comparison near the headshot discussion: preserved supplied sheet, approved crown
repair and selected badged headshot. The exact supplied JPEG was checked against its recorded
SHA-256. Web copies are resized only; the originals and approved repair remain unchanged. The
comparison is explicitly labeled as project assets, separate from theater illustrations, with
responsive paired cards on desktop and stacked cards on phones.

Machinery adds a stand-in blocking rehearsal before the first code-only exhibit and a matched
paused/resumed station before the checkpoint evidence. Its phase labels are HTML. The adjacent
text retains the warning that the checkpoint must survive on the runtime; the image does not
claim portable state or unattended operation. Existing scene selections and evidence stay intact.

Thirteen tests and preview/production builds pass. Fifty page/theme/viewport checks cover 150
image renders across five widths and both themes, including all three source assets. No scene
placeholders, page overflow or image-loading failures were found. New scene and source-asset
phone/desktop renders were visually inspected. Production output still excludes the drafts.

## Sarah voice auditions and grounded clipboard — December 1

Mike approved adding the voice comparison and flagged a floating clipboard in the paused scene.
Five original MP3s were retrieved from private Drive and matched against the show’s recorded
SHA-256 fingerprints. Three new web excerpts use the same words, ending after “then add a lock,”
and run 5.86, 5.46 and 5.29 seconds. Two optional context excerpts retain Monica’s question before
the same Sarah phrase and run 15.88 and 15.31 seconds. Known-text alignment ran locally with
PocketSphinx; no audio was sent to an external transcription provider. Web preparation applies
constant loudness gain and a short fade within the final pause, with pitch and pace preserved.
Original audio stays unchanged and private. The public audio manifest contains only labels,
paths, durations and transcripts; voice IDs and private provenance stay outside the repo.

Native players sit below the voice-selection illustration, identify candidate 3 as selected,
and include shared and context transcripts. Nothing autoplays or preloads audio. Starting one
player pauses the others, and collapsing the optional context stops its hidden playback. Controls
follow the site theme and fit narrow screens. The obsolete hosting note is replaced.

Pause/resume v02 puts the left clipboard flat on the desk with contact shadows. The right-hand
resumed scene is retained. This single image revision was quoted at 2 Higgsfield credits. Its
PNG master is private in Drive, verified by fresh download and byte/SHA-256 comparison.

Thirteen tests and preview/production builds pass. Twenty page/theme/viewport checks cover
80 image renders, 50 audio-player metadata checks and ten playback-interaction checks across
five widths and both themes. No overflow, failed media, eager audio requests or page errors.
Phone audio controls and corrected paused clipboard were visually inspected. Production still
excludes all unpublished routes.

## Introduction and personal commentary — December 1

The new Introduction child is titled Why I built an AI roundtable. It opens with the approved
143-word summary, including the corrected account of character design, memory, research and
production rules shaping model responses. What building it meant to me is moved from Overview
verbatim, followed by the approved invitation to explore and start a project of your own.
The production lessons paragraph remains on Overview, now referring to production pages.

Shared project navigation, overview chapter links, hierarchy and previous/next controls include
all six pages. Reading order begins Overview → Introduction → Cast & design. The introduction
source is preserved as an approved private-wiki draft and a reviewed public snapshot. The
production build guard now explicitly checks the introduction route too.

Thirteen tests, preview and production builds pass. Sixty route/theme/viewport checks cover
320, 390, 768, 1024 and 1440 pixels in both themes, including all 360 project-navigation links,
current-page state, noindex, previous/next targets and no page overflow. Markdown comparison
verifies the commentary byte-for-byte; rendered comparison allows the site’s existing smart
punctuation. Phone and desktop introduction renders were visually inspected.

## Introduction becomes the front door — December 1

The project’s main route now renders the approved introduction, with Start here selected in
navigation. The former overview lives at /overview/ under Production overview, with a shortened
opening that leads into the existing booking image, process diagram and chapter links. The
introduction Markdown is unchanged. Its opening CTA reads Explore how it’s made and leads to
the production overview; the remaining order is cast, machinery, episode production, cloud.
All child back links return to the introduction at the main project route.

A preview-only Astro build integration emits Cloudflare 301 rules for the former /introduction/
address (with and without trailing slash). It emits no duplicate introduction HTML. The build
guard verifies the redirect and excludes it, as well as every draft route, from production even
with a leftover local preview flag. Existing immutable preview deployments retain their historical
content; the branch alias and each new deployment use the new entry point.

Thirteen tests and preview/production builds pass. Sixty route/theme/viewport checks validate all
360 project-navigation links, current-page/noindex state, previous/next order, back links and
no overflow across five widths and both themes. The intro source remains byte-for-byte identical.
The redirect artifact was checked; the 320px opening CTA and navigation were visually inspected.
