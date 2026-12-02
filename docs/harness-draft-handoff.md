# Horse and Harness preview — session handoff

Updated December 2, 2026. This is the current-state guide; the chronological validation and
implementation record is [harness-draft-preview.md](harness-draft-preview.md).

## Resume here

- Repository: `mikecirrotti/mikecirrotti.com`.
- Working branch: `codex/harness-draft-preview-20261129`.
- Last functional commit: `b7cafef` — introduction becomes the project landing page.
- Stable preview: https://codex-harness-draft-preview.mikecirrotti-com.pages.dev/work/the-horse-and-the-harness/
- Confirmed functional snapshot: https://3a24ac24.mikecirrotti-com.pages.dev/work/the-horse-and-the-harness/
- Publication to the main site has not been requested. Continue on this preview branch.

The implementation is complete for the latest requests. Mike's December 2 reflection reinforces
the existing editorial direction; it did not request another copy revision.

## Current reading order

| Navigation | Route beneath `/work/the-horse-and-the-harness/` |
| --- | --- |
| Start here | main project route |
| Production overview | `overview/` |
| Cast & design | `made-once/` |
| Production pipeline | `machinery/` |
| Episode production | `every-episode/` |
| Cloud workflow | `diagram/` |

The landing page contains the approved 143-word summary, personal commentary preserved verbatim,
and closing invitation. Its button, “Explore how it’s made,” leads to the overview. Shared
navigation and previous/next controls follow the order above; child back links return to Start
here. The legacy `introduction/` route redirects to the landing page in preview builds only.

## Copy and media decisions to preserve

- Character profiles, accumulated memory, research, director cues and production rules shape
  model responses. Avoid saying models do most of the work.
- Creative judgment motivated the project; coding agents made its implementation manageable.
  Keep the approved personal paragraph as written.
- Twelve theater illustrations plus three actual Sarah assets are present. Preserve the shared
  theater aesthetic and distinguish illustrative metaphors from actual project evidence.
- `pause-resume` uses v02: the paused clipboard rests flat on the desk. The floating v01 is superseded.
- The scene manifest distinguishes individually approved images from delegated preview selections.
- Sarah's three same-phrase previews are about 5.3–5.9 seconds. Candidate 3 is selected; two
  optional Monica comparisons are about 16 seconds. Transcripts are included. Native players
  neither autoplay nor preload, pause each other, and stop hidden context playback when closed.
- Original media stays private. Web images and MP3 excerpts are self-contained in this repository;
  the site does not depend on signed provider URLs or Drive embeds.

## Files to inspect before editing

- `preview-content/harness/*.md`: six reviewed public content snapshots.
- `preview-content/harness-scenes.json`: selected image versions, paths, dimensions and alt text.
- `preview-content/harness-audio.json`: public excerpt paths, durations and transcripts.
- `public/assets/harness/`: committed WebP and MP3 web copies.
- `src/pages/work/the-horse-and-the-harness/[...page].astro`: route mapping, shared layout,
  chapter order and audio behavior. The `introduction` content ID maps to the main project route.
- `scripts/prepare-harness-drafts.py`: private wiki exports → ignored `.drafts/`, including the
  approved placements and separation of the introduction from the production overview.
- `src/lib/harness-preview.mjs`, `astro.config.mjs`, `scripts/check-harness-drafts.mjs`: preview
  gate, preview-only legacy redirect and emitted-build checks.

The private wiki holds approved source prose, image planning and decisions. Consult it before
changing that material. Reconcile any approved source changes with the preparation script and
public snapshots. Do not copy private provenance records into this public repository.

## Reproduce from a fresh checkout

Node 24 is required. The committed snapshots and assets are sufficient; private exports and
generation/audio tools are not needed just to build the review version.

```sh
npm ci
npm test
CF_PAGES=1 CF_PAGES_BRANCH=codex/harness-draft-preview-20261129 npm run build
```

To verify production exclusion, including a leftover local flag:

```sh
CF_PAGES=1 CF_PAGES_BRANCH=main HARNESS_DRAFT_PREVIEW=1 npm run build
```

Local `HARNESS_DRAFT_PREVIEW=1` builds without `CF_PAGES` read ignored `.drafts/`, not the committed
snapshots. Use the commands above on a fresh checkout. For private-export regeneration, follow
the preparation instructions in the implementation record and review the diff before copying
generated pages into `preview-content/harness/`.

Phone reviews use the existing Cloudflare branch preview. A local server or an environment HTTP
portal is not required. Pushing this branch triggers Cloudflare; verify the latest commit's
Cloudflare check and returned preview URL. Refresh the commit's checks when polling: the initial
in-progress check can be superseded by a new successful check run.

## Validation and remaining work

On December 2, all 13 existing tests and both preview/production builds passed. All 35 referenced
media paths exist and are tracked. The latest functional change also passed 60 page/theme/width
checks covering 360 navigation links, reading order, noindex, back links and no overflow. The
approved introduction was compared byte-for-byte. Audio behavior and image delivery were
separately checked during their implementation; details are in the chronological record.

The production build excludes all draft routes and the legacy redirect. Public indexes and
sitemaps omit the series; the drafts use noindex and omit canonical publication claims. The
unlisted preview and its GitHub source remain accessible without sign-in, as authorized.

No required implementation tasks or active generation jobs remain. Next work should follow
Mike's review of the current preview. Additional set-building/checking imagery and a scroll-scrub
video remain ideas, not outstanding commissioned work. Earlier generation batches are complete;
their spending ceilings are not a recurring allowance. Main-site publication is a separate step.

Original masters and voice sources are in the show's private Drive. Some optional detailed
generation receipts remain workspace-local; the private-wiki handoff identifies these and the
recorded upload restrictions. The committed preview builds independently of those receipts.
