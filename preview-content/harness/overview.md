# How The Horse and the Harness is made, from character card to YouTube

The Horse and the Harness is a roundtable show about AI where every voice is synthetic: a host,
Monica, and a panel of up to four "seats" drawn from nine characters I developed. Each panelist
runs on a different provider's model. The model is the horse, raw power, and the harness is
the surrounding tools and controls intended to make it useful and safer. As of November 2026 the show has an
introduction and four episodes on YouTube. These pages are about how they're made, written for
someone building a pipeline like it, so I've tried to include the choices that cost me a rerun as
well as the ones I'd make again.

<figure class="scene scene-image" data-scene="episode-booking"><img src="/assets/harness/episode-booking-v01-1408.webp" srcset="/assets/harness/episode-booking-v01-704.webp 704w, /assets/harness/episode-booking-v01-1408.webp 1408w" sizes="(max-width:799px) calc(100vw - 2.5rem), 42rem" width="1408" height="786" loading="lazy" decoding="async" alt="Theater metaphor: Monica, Daniel, Sarah, Luis and Katie gather at the booking table, with Edward, Iryna, Jack, Nadia and Tariq behind them." /><figcaption><strong>One recurring cast. A different panel for each topic.</strong>Monica hosts this episode with Daniel, Sarah, Luis and Katie. Other recurring guests: Edward, Iryna, Jack, Nadia and Tariq.<p><a href="/assets/harness/episode-booking-v01-1408.webp">View full image</a></p> <span class="illustration-label">AI-generated theater illustration.</span></figcaption></figure>



I built it over about three weeks in November, working with coding agents and learning the agent
infrastructure as I went. The code uses LangGraph to organize the steps, OpenRouter for model
calls, ElevenLabs for voices, and YouTube's API, its software interface, for uploads.
The files live in a repository, where their version history is kept. I used analogies from theater production
to understand the engineering choices as I built it.

By the fourth episode, I could take the show through production and release without using my
laptop at all. Codex's Drive connector handled the large media files, and its cloud environment
held the credentials needed to upload the approved video to YouTube as Private. I still reviewed
the research, script, sound, picture and listing, then made the episode public myself.

<nav class="project-index" aria-label="Explore this project"><a href="/work/the-horse-and-the-harness/made-once/">Podcast cast, voices and visual identity →</a><a href="/work/the-horse-and-the-harness/machinery/">Building a podcast production pipeline →</a><a href="/work/the-horse-and-the-harness/every-episode/">Producing an AI roundtable episode →</a><a href="/work/the-horse-and-the-harness/diagram/">The podcast’s cloud production workflow →</a></nav>

<figure class="process-diagram" data-diagram="episode-overview"><figcaption><span class="diagram-label">Implementation diagram · adapted from Figure 1</span><strong>An episode, end to end</strong></figcaption><svg class="diagram-wide" viewBox="0 0 630 270" role="img" aria-labelledby="episode-overview-wide-title episode-overview-wide-desc"><title id="episode-overview-wide-title">An episode, end to end</title><desc id="episode-overview-wide-desc">Six stages: research, green room, script, sound, picture and release. Model work and code checks precede my research, script and media decisions. Sound is approved before picture; upload is private before I make it public.</desc><defs><marker id="arrow-episode-overview-wide" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><path class="process-arrow " d="M195 58H220" marker-end="url(#arrow-episode-overview-wide)"/><path class="process-arrow " d="M410 58H435" marker-end="url(#arrow-episode-overview-wide)"/><path class="process-arrow " d="M435 210H410" marker-end="url(#arrow-episode-overview-wide)"/><path class="process-arrow " d="M220 210H195" marker-end="url(#arrow-episode-overview-wide)"/><path class="process-arrow " d="M530 108V158" marker-end="url(#arrow-episode-overview-wide)"/><g class="process-node"><rect x="5" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="17" y="26">MODEL + CODE</text><text class="process-title" x="17" y="50">1 · Research</text><text class="process-detail" x="17" y="70">Questions → dossiers</text><path class="decision-mark" d="M21 83l5 5-5 5-5-5z"/><text class="process-decision" x="32" y="92">Spend / dossiers</text></g><g class="process-node"><rect x="220" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="232" y="26">MODEL + CODE</text><text class="process-title" x="232" y="50">2 · Green room</text><text class="process-detail" x="232" y="70">Briefs → follow-ups</text><path class="decision-mark" d="M236 83l5 5-5 5-5-5z"/><text class="process-decision" x="247" y="92">Follow-up review</text></g><g class="process-node"><rect x="435" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="447" y="26">MODEL + CODE</text><text class="process-title" x="447" y="50">3 · Script</text><text class="process-detail" x="447" y="70">Cue → response</text><path class="decision-mark" d="M451 83l5 5-5 5-5-5z"/><text class="process-decision" x="462" y="92">Script + fact sheet</text></g><g class="process-node"><rect x="435" y="160" width="190" height="100" rx="6"/><text class="process-kind" x="447" y="178">MODEL + CODE</text><text class="process-title" x="447" y="202">4 · Sound</text><text class="process-detail" x="447" y="222">Voices → checked mix</text><path class="decision-mark" d="M451 235l5 5-5 5-5-5z"/><text class="process-decision" x="462" y="244">Approve MP3</text></g><g class="process-node"><rect x="220" y="160" width="190" height="100" rx="6"/><text class="process-kind" x="232" y="178">CODE</text><text class="process-title" x="232" y="202">5 · Picture</text><text class="process-detail" x="232" y="222">Frames + captions</text><path class="decision-mark" d="M236 235l5 5-5 5-5-5z"/><text class="process-decision" x="247" y="244">Approve picture</text></g><g class="process-node"><rect x="5" y="160" width="190" height="100" rx="6"/><text class="process-kind" x="17" y="178">CODE + MY DECISION</text><text class="process-title" x="17" y="202">6 · Release</text><text class="process-detail" x="17" y="222">Private → public</text><path class="decision-mark" d="M21 235l5 5-5 5-5-5z"/><text class="process-decision" x="32" y="244">Make public</text></g></svg><svg class="diagram-mobile" viewBox="0 0 280 790" role="img" aria-labelledby="episode-overview-mobile-title episode-overview-mobile-desc"><title id="episode-overview-mobile-title">An episode, end to end</title><desc id="episode-overview-mobile-desc">Six stages: research, green room, script, sound, picture and release. Model work and code checks precede my research, script and media decisions. Sound is approved before picture; upload is private before I make it public.</desc><defs><marker id="arrow-episode-overview-mobile" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><path class="process-arrow " d="M140 112V140" marker-end="url(#arrow-episode-overview-mobile)"/><path class="process-arrow " d="M140 242V270" marker-end="url(#arrow-episode-overview-mobile)"/><path class="process-arrow " d="M140 372V400" marker-end="url(#arrow-episode-overview-mobile)"/><path class="process-arrow " d="M140 502V530" marker-end="url(#arrow-episode-overview-mobile)"/><path class="process-arrow " d="M140 632V660" marker-end="url(#arrow-episode-overview-mobile)"/><g class="process-node"><rect x="18" y="12" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="30">MODEL + CODE</text><text class="process-title" x="30" y="54">1 · Research</text><text class="process-detail" x="30" y="74">Questions → dossiers</text><path class="decision-mark" d="M34 87l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="96">Spend / dossiers</text></g><g class="process-node"><rect x="18" y="142" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="160">MODEL + CODE</text><text class="process-title" x="30" y="184">2 · Green room</text><text class="process-detail" x="30" y="204">Briefs → follow-ups</text><path class="decision-mark" d="M34 217l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="226">Follow-up review</text></g><g class="process-node"><rect x="18" y="272" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="290">MODEL + CODE</text><text class="process-title" x="30" y="314">3 · Script</text><text class="process-detail" x="30" y="334">Cue → response</text><path class="decision-mark" d="M34 347l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="356">Script + fact sheet</text></g><g class="process-node"><rect x="18" y="402" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="420">MODEL + CODE</text><text class="process-title" x="30" y="444">4 · Sound</text><text class="process-detail" x="30" y="464">Voices → checked mix</text><path class="decision-mark" d="M34 477l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="486">Approve MP3</text></g><g class="process-node"><rect x="18" y="532" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="550">CODE</text><text class="process-title" x="30" y="574">5 · Picture</text><text class="process-detail" x="30" y="594">Frames + captions</text><path class="decision-mark" d="M34 607l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="616">Approve picture</text></g><g class="process-node"><rect x="18" y="662" width="244" height="100" rx="6"/><text class="process-kind" x="30" y="680">CODE + MY DECISION</text><text class="process-title" x="30" y="704">6 · Release</text><text class="process-detail" x="30" y="724">Private → public</text><path class="decision-mark" d="M34 737l5 5-5 5-5-5z"/><text class="process-decision" x="45" y="746">Make public</text></g></svg><p class="diagram-caption">A simplified S1 E4 production flow. Diamonds mark my decisions; the labels distinguish model work and code. Checks run throughout, including quote checks before dossier approval and file fingerprints before upload.</p><p class="diagram-source">Source: Cast-Led Episode Pipeline, figure 1; redrawn for these S1 E4 pages. Diagram of the process, rather than a recorded run output.</p></figure>

## One episode, start to finish

These pages follow one panelist, Sarah, the panel's scientist, mostly through the latest episode,
S1 E4, *The click: what does an approval actually prove?*, from the topic I approved to the video on
YouTube. Roughly, in order:

1. Casting. Each character has a card (demeanor, a perspective on a few standing topics, a
   backstory), a headshot begun in Higgsfield (Sarah's needed an approved crown repair), and a designed ElevenLabs voice, never cloned
   from a real person and distinct enough that you can tell who's talking without captions. I
   approved every one. A returning panelist also brings its working memory of the episodes it was
   in (step 5 says how that file is made).
2. Research. Each booked panelist's own model writes a research request from its card, its
   memory of prior episodes it participated in, and the topic: its questions, its lane, the
   strongest case against its own view, and what would change its mind. Where its memory says it
   meant to look into something next time, or couldn't answer a colleague's point last time, that
   shapes the questions. The "dramaturg," a research step, answers those requests with web searches through
   OpenRouter and writes a dossier per panelist, with claims quoted alongside their web addresses.
3. The green room. Each panelist writes a position memo from its own dossier and its memory,
   then sees the others' positions but never their research. The director maps who agrees and who clashes.
   Panelists can file a couple of follow-up requests, and the director approves only the ones that
   don't duplicate what someone else already found.
4. The script. The director picks each next speaker and gives a short "whisper" about why
   (e.g. answer Iryna's question about accountability), and each panelist's model writes its own
   lines. Monica opens, closes, and never lets more than four panel turns pass without her. Her
   framing can tie the topic to an earlier episode, and a returning panelist is cued to call back
   to a point from last time in a sentence rather than argue it all over again.
5. Memory. After I approve the script, code copies what each panelist said aloud into its
   record, and the panelist's own model writes a short reflection. Before the next booking, code
   rebuilds the working memory from those: the last episode in full, the two or three before it
   summarized, older ones reduced to positions held and changed. That's the file steps 2 to 4 read,
   and no model ever writes to a character's card.
6. Voices, the edit and the picture. Each line is rendered in its seat's voice, stitched
   between a banjo intro and outro, leveled to podcast loudness, and transcribed back to text to
   catch misread words. Then it's laid under a video where whoever is speaking is lit.
7. Publishing. The YouTube title, description, chapters and source links are assembled from the
   records the earlier steps left behind, checked, and uploaded through YouTube's API as Private.
   Making it public is my click in YouTube Studio.

## Two kinds of control

The pipeline is controlled in two ways, and every page below keeps them apart.

The first is deterministic checks: code that passes or fails the same way every time, with no model
involved. Every quote in a dossier is looked for in the pages the search actually returned. The
map's leak check strikes lines carrying a web address or a figure found in a dossier, so panelists
can discuss positions without receiving the underlying research. A panelist's model call is
refused if it carries any tools, because dossiers bring web pages' words into its prompt, and a seat
able to act on them might be steered by whoever wrote the page. Before upload, each file's SHA-256, a fingerprint of its exact bytes, must match its approval record.
A separate check rejects descriptions with a model's name, the word "draft," or a link outside an
approved dossier. In theater terms this is the stage manager's checklist: nobody's taste is involved, and it
runs every night.

The second is approval pauses, where the run stops and waits for me, sometimes for days, and then
resumes in a later process from the point it saved. Five are built into the graph: the research
spend, each dossier (or a narrower second search for the questions it didn't answer), the follow-up
rulings, the script, and the finished media. Since S1 E4, I approve the MP3 before the video is rendered, then review the
picture against that sound. Others sit
outside it: every headshot and voice, the thumbnail, the YouTube listing, and making the video
public. These are the director's notes. Some are artistic judgment (a seat reading too fast, a
sentence that sounds like other words when spoken), and some are verification, like comparing a
dossier with its sources. Where code could decide something, I tried to let it, and kept the
pauses for what I'd actually want to judge myself.

## Everything leaves a record

Each step writes down what it did, and later steps build on those records rather than on anyone's
memory of what happened. Every paid call writes a receipt before processing its result further. It records the provider,
model actually served, tokens as units of text, cost, and request ID. A local ledger imports each
record once and checks its total against OpenRouter's own. The edit's cue sheet sets the video's timing: each
portrait is lit for exactly as long as that seat's clips play, the way lighting cues are written from
the script. Selected cue-sheet timings become YouTube's chapter timestamps. The approved dossiers give
the description its source links. So by the time I'm writing a YouTube listing, most of it was
decided upstream, and the check is really asking whether it still agrees with the record.

By its receipts, S1 E4's first full run cost about $2.64 across 59 model calls, which made 66 web
searches between them. Fifteen new voice takes used 11,483 characters on an ElevenLabs subscription;
the opening was reused. The approved episode runs 11 minutes 55 seconds. Those model-call figures
include retries and reflections, but leave out transcription and later listing work. For scale, S1 E2's first run came to about $3.71 across 95 calls and 69
searches.

The pages below come in three groups. The first is what was made once, before any episode: the
cast, the look and sound of the show, and the YouTube channel. The second is what was built once and
runs every episode: the orchestration graph, a map of steps whose first version used stand-in dialogue, and the rules
kept in code and in the instructions my coding agents follow. The third is what happens every episode: research, the green room and
script, season memory, voices and the edit, the picture, and publishing. A last page diagrams the cloud route used for S1 E4, with the graph board as its interactive companion.

```
How The Horse and the Harness is made
├── Made once (pre-production)
│   ├── Casting ............... cards, headshots, voices
│   ├── Look and sound ........ backdrop, banjo intro and outro, AI badges
│   └── The channel ........... sign-in, playlist, verification
├── Built once, runs every episode (the machinery)
│   ├── The stage ............. graph, pauses, checkpointer
│   └── Rules in code ......... checks, receipts, AGENTS.md and skills
├── Every episode (the run)
│   ├── Research .............. [pause: spend]  [pause: dossiers]
│   ├── Green room ............ [pause: follow-ups]
│   ├── Script ................ [pause: script]
│   ├── Season memory
│   ├── Voices and the edit
│   ├── Picture and captions .. [approve MP3 → render video → approve picture]
│   └── Publishing ............ uploaded Private; public is my click
└── The whole diagram
```

## What building it meant to me

By episode four, I was working through the podcast's design and production while commuting on a train, using an iPhone with a cellular connection. The code ran in a configured cloud environment, with the media transfers and YouTube upload handled there too. I could review a script, ask for changes and take an episode through to publication without opening my laptop.

I began this project wanting to demonstrate what I'd learned about building with AI agents throughout 2026. Along the way, I proved to myself that I could bring orchestration, secret management and external services together into something I actually wanted to use. I hadn't expected how much of that work would be possible from my phone. Having spent so long treating a laptop as the starting point, I found that change profound.

I wouldn't have pursued a podcast like this in my free time without these tools. What drew me in was the judgment involved, artistic judgment I daresay: shaping the characters, deciding what made a discussion worthwhile, and helping it reach an audience. Writing and troubleshooting every line of code without support would have demanded more time and attention than I wanted to give that part. Working with coding agents made the whole project worth attempting.

Then there was a connection I hadn't anticipated. I worked in theater production in high school and college, building sets and working on lighting rather than performing onstage. I loved the preparation and the thrill of the control room during a performance.

As I developed the characters and reviewed their research, I started to recognize some of that feeling. Giving feedback on a script or a line brought back the satisfaction of helping performers deliver something worthwhile for an audience. These panelists are fictional and their voices are synthetic, but I felt a version of the same creative pleasure I remembered from school.

I hope listeners find the discussions insightful and engaging. I also hope seeing how the show was made encourages someone to attempt a project they previously wouldn't have considered, with thoughtful choices about the capabilities and infrastructure behind it.

Each page ends with what went wrong in it. A few previews: a JSON schema I asked for was
silently ignored once web search was on, and a limit called `max_tool_calls` counted steps rather
than searches, so it never stopped them. And a run saved before I added a new field to its state
crashed when I came back days later to approve it, which is probably the mistake most specific to
pipelines that pause.
