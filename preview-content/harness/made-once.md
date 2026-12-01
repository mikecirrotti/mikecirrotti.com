# Made once: pre-production

Before the first episode, three things were made once and reused every time since: the cast, the
look and sound of the show, and the YouTube channel. In theater terms this is pre-production:
casting, building the set, writing the house music and getting the venue licensed. Each one was
my call by eye or by ear, and each one was then fixed in a file so no episode has to make it again.

## Casting

Before any model writes a line, each of the show's ten characters exists three ways: as a card that
says who they are, a headshot that shows it, and a voice. Monica is the standing host, and the
other nine are one pool of panelists, booked a few at a time by how well they fit the topic. I spent
more time on this part than on any other.

<figure class="scene scene-image" data-scene="casting-booking"><img src="/assets/harness/casting-booking-v01-1056.webp" srcset="/assets/harness/casting-booking-v01-528.webp 528w, /assets/harness/casting-booking-v01-1056.webp 1056w" sizes="(max-width:799px) calc(100vw - 2.5rem), 42rem" width="1056" height="708" loading="lazy" decoding="async" alt="Theater metaphor: character-development materials for Sarah lie on a worktable: a card portfolio, a sheet with her portrait and full-body design, audition cards and headphones." /><figcaption><strong>Creating the cast</strong>Each character starts with a card, a character sheet and a voice I choose. <span class="illustration-label">AI-generated theater illustration.</span></figcaption></figure>

Here is what Sarah is made of, before following her through S1 E4:

```text
Sarah, one of ten fictional characters
├── Card (cast/sarah.md, changed only by hand)
│   ├── depth check; lane: papers, benchmarks, evaluation reports
│   ├── background, temperament, blind spot, analogies
│   └── voice brief → three design rounds → chosen voice
├── Headshot
│   ├── supplied Higgsfield character sheet, kept unchanged
│   ├── cropped crown repaired with my approval (Sarah-only exception)
│   └── white background → circle → violet AI badge
└── Memory → research request → dossier → her S1 E4 lines
```

<figure class="process-diagram" data-diagram="casting-context"><figcaption><span class="diagram-label">Implementation diagram · adapted from Figure 2</span><strong>What comes together at a booking</strong></figcaption><svg class="diagram-wide" viewBox="0 0 630 315" role="img" aria-labelledby="casting-context-wide-title casting-context-wide-desc"><title id="casting-context-wide-title">What comes together at a booking</title><desc id="casting-context-wide-desc">Sarah’s manually maintained character card, prior episode memory and selected model come together at booking, with the topic. Her model writes her request, position memo and dialogue. Changing the model does not rewrite her character card.</desc><defs><marker id="arrow-casting-context-wide" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><g class="process-node"><rect x="5" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="17" y="26">EDITED BY ME</text><text class="process-title" x="17" y="50">Character card</text><text class="process-detail" x="17" y="70">Role and research lane</text></g><path class="process-arrow " d="M100 108V145H315V175" marker-end="url(#arrow-casting-context-wide)"/><g class="process-node"><rect x="220" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="232" y="26">CODE + MODEL</text><text class="process-title" x="232" y="50">Earlier memory</text><text class="process-detail" x="232" y="70">Prior episodes only</text></g><path class="process-arrow " d="M315 108V145H315V175" marker-end="url(#arrow-casting-context-wide)"/><g class="process-node"><rect x="435" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="447" y="26">BOOKING CONFIG</text><text class="process-title" x="447" y="50">Selected model</text><text class="process-detail" x="447" y="70">The actor for this seat</text></g><path class="process-arrow " d="M530 108V145H315V175" marker-end="url(#arrow-casting-context-wide)"/><g class="process-node"><rect x="185" y="177" width="260" height="100" rx="6"/><text class="process-kind" x="197" y="195">RESEARCH / MEMO / LINE</text><text class="process-title" x="197" y="219">Sarah · booked seat</text><text class="process-detail" x="197" y="239">Topic + these inputs</text></g><text class="process-note" x="315" y="305" text-anchor="middle">Card and memory supply context; the selected model writes.</text></svg><svg class="diagram-mobile" viewBox="0 0 280 590" role="img" aria-labelledby="casting-context-mobile-title casting-context-mobile-desc"><title id="casting-context-mobile-title">What comes together at a booking</title><desc id="casting-context-mobile-desc">Sarah’s manually maintained character card, prior episode memory and selected model come together at booking, with the topic. Her model writes her request, position memo and dialogue. Changing the model does not rewrite her character card.</desc><defs><marker id="arrow-casting-context-mobile" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><g class="process-node"><rect x="38" y="12" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="30">EDITED BY ME</text><text class="process-title" x="50" y="54">Character card</text><text class="process-detail" x="50" y="74">Role and research lane</text></g><path class="process-arrow " d="M38 62H18V422H36" marker-end="url(#arrow-casting-context-mobile)"/><g class="process-node"><rect x="38" y="132" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="150">CODE + MODEL</text><text class="process-title" x="50" y="174">Earlier memory</text><text class="process-detail" x="50" y="194">Prior episodes only</text></g><path class="process-arrow " d="M38 182H18V422H36" marker-end="url(#arrow-casting-context-mobile)"/><g class="process-node"><rect x="38" y="252" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="270">BOOKING CONFIG</text><text class="process-title" x="50" y="294">Selected model</text><text class="process-detail" x="50" y="314">The actor for this seat</text></g><path class="process-arrow " d="M38 302H18V422H36" marker-end="url(#arrow-casting-context-mobile)"/><g class="process-node"><rect x="38" y="372" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="390">RESEARCH / MEMO / LINE</text><text class="process-title" x="50" y="414">Sarah · booked seat</text><text class="process-detail" x="50" y="434">Topic + these inputs</text></g><text class="process-note" x="38" y="505">Card and memory supply context.</text><text class="process-note" x="38" y="528">The selected model writes.</text><text class="process-note" x="38" y="551">A new booking reuses the character.</text></svg><p class="diagram-caption">Sarah is the through-line. Her card stays mine; memory grows across episodes; the selected model supplies the response.</p><p class="diagram-source">Source: Cast-Led Episode Pipeline, figure 2; redrawn for these S1 E4 pages. Diagram of the process, rather than a recorded run output.</p></figure>

### The cards

I wrote the cards over four days in October, in my notes, before there was any code. They started
from the cards behind a private morning podcast I already had. Two habits carried over: a "Knows"
line limiting what each character should talk about, and a "Never" line. Each card now covers about the same ground. There's a background,
a temperament and where it comes from, and what the character is excited by and worried about. Then
what they're right about when others miss it, a blind spot, an analogy palette, a standing rival on
the panel, and a voice brief. Each card carries a date for every decision, so I can tell what was
settled and when.

Sarah is the panel's scientist. Her card gives her a PhD in epidemiology and a habit of asking
what a number was measured against. Her questions should be generous rather than a gotcha. Her
blind spot is that she can stall on uncertainty while someone else has to decide. Those choices
matter in S1 E4, when she asks what the approval-interface study actually tested.

> **Exhibit 1 · Sarah's card: the question and the limit behind it**  
> Made by: me, with decisions dated in the card  
> Checked by: the lane is read by code; characterization is judged by me  
> Approved: me, card decisions October 16–17, 2026  
> Source: `cast/sarah.md`, Manner, Knows, Blind spot and Never; excerpts below
>
> Manner: Her checks arrive as a gently asked, excellent question, or as a thoughtfully delivered clarifying insight, not as a gotcha. The skepticism is real; the delivery is generous.
>
> Knows: the evaluation slice: benchmarks, baselines, data, counter-evidence.
>
> Blind spot: can stall on uncertainty; the operator pushes to decide anyway.
>
> Never: states a number without its source and baseline.

Two more files sit beside the ten cards. An ensemble card holds the rules for the whole panel. It has
the spoken disclosure that every panelist is a fictional AI personality with a synthetic voice, and
each seat's starting position on a few recurring debates (is there a bubble, is software as a
service dead, etc.). It also says how each of the fifteen pairs among the original six gets along. An
audience card describes the listener: new to AI, enthusiastic, listening once a week for about ten
minutes, usually while doing something else, and put off by jargon and by being talked down to.

The cards are Markdown, plain-text files with formatting marks. Each panelist's system prompt,
the standing instructions before each task, contains its whole card and the audience card. Two fields sit at the top. `check` names one of three
jobs a seat does for the listener (depth, clarity or "so what"), and the model reads it with the
rest of the card. `lane` names the kinds of sources a seat researches (Sarah's is papers, benchmarks and
evaluation reports), and that one is also read by code: it goes into the seat's research request
and into the director's list of who covers what. Monica's lane is none, on purpose: she asks, and
she doesn't research.

One rule matters more than it looks: no model ever writes to a card. A panelist's memory grows after every show. The card stays mine and only changes by hand,
so the character has a fixed reference over a season.

### The headshots

Each headshot started as a character sheet from Higgsfield, generated from a brief written from the
card. The brief separated the card's facts from what it called "proposed physical
casting choices, not established biography," so the image couldn't quietly add a backstory. I
reviewed each sheet by eye. Sarah's close-up cut off the crown of her hair despite the brief asking
for headroom. I approved a repair with OpenAI image generation, preserving her face and clothing.
The supplied sheet remains unchanged; the added hair is a plausible reconstruction.

<figure class="scene artifact-comparison" data-exhibit="sarah-headshots"><div class="artifact-grid"><div class="artifact-item artifact-sheet"><span class="artifact-label">The preserved supplied sheet</span><img src="/assets/harness/sarah-supplied-sheet-1056.webp" srcset="/assets/harness/sarah-supplied-sheet-528.webp 528w, /assets/harness/sarah-supplied-sheet-1056.webp 1056w" sizes="(max-width:499px) calc(100vw - 2.5rem), 42rem" width="1056" height="597" loading="lazy" decoding="async" alt="Sarah’s original character sheet: the left close-up cuts off the crown of her hair, while the full-body view includes her complete head and shoes." /></div><div class="artifact-item artifact-repair"><span class="artifact-label">The approved crown repair</span><img src="/assets/harness/sarah-crown-repaired-528.webp" srcset="/assets/harness/sarah-crown-repaired-264.webp 264w, /assets/harness/sarah-crown-repaired-528.webp 528w" sizes="(max-width:499px) calc(100vw - 2.5rem), 21rem" width="528" height="528" loading="lazy" decoding="async" alt="Sarah’s approved square portrait with the reconstructed crown and space above her hair." /></div><div class="artifact-item artifact-selected"><span class="artifact-label">The selected show headshot</span><img src="/assets/harness/sarah-selected-headshot-528.webp" srcset="/assets/harness/sarah-selected-headshot-264.webp 264w, /assets/harness/sarah-selected-headshot-528.webp 528w" sizes="(max-width:499px) calc(100vw - 2.5rem), 21rem" width="528" height="528" loading="lazy" decoding="async" alt="Sarah’s selected circular headshot with a white background and a violet AI badge." /></div></div><figcaption><strong>From character sheet to show headshot</strong>The supplied sheet stays unchanged. The crown repair is a generated reconstruction; the selected circle retains it and adds the show’s AI badge. <span class="illustration-label">Actual project assets, shown as web-sized copies.</span></figcaption></figure>

> **Exhibit 2 · Sarah's sheet and the headroom it missed**  
> Made by: Higgsfield, from a brief based on her card; sheet supplied by me  
> Checked by: me, by eye; the close-up crops the crown  
> Approved: me, preserved sheet and repaired headshot, November 5, 2026  
> Source: `assets/cast/sarah/generation-v01.json` and `README.md`
>
> Brief excerpt: Show the ENTIRE head, crown and all hair in the left portrait. Leave a clearly visible continuous band of plain white background ABOVE the highest hair.
>
> The supplied sheet is 1536 × 869. Its full-body view has her complete head; the close-up is the view that needed repair.

After that repair, ordinary image tools prepared the approved portrait: a white background,
a circular mask and a violet badge with a sparkle and "AI" in the corner. The badge travels with
the image. The geometry record distinguishes the earlier generated repair from this step, which
does no generation. Each original and derived image has its SHA-256 recorded, a fingerprint used to check its exact bytes.

> **Exhibit 3 · Sarah's repaired portrait beside her selected badged circle**  
> Made by: OpenAI for the approved crown repair; code for background, mask and badge  
> Checked by: code records preserved pixels, geometry and badge clearance  
> Approved: me, background-clean v01 selected November 5, 2026  
> Source: `assets/cast/sarah/README.md`, `headshot-crown-repaired-v01.json` and `headshot-background-clean-v01.json`
>
> Selected image: `assets/cast/sarah/public/headshot-circle-background-clean-v01-ai.png`.
>
> The clean-background step records `generative_edit_this_step: false` and `prior_source_history: "Existing approved crown repair retained"`. It verifies 525,148 fully opaque interior pixels. The added crown remains a generated reconstruction.

### The voices

The voices are designed in ElevenLabs, never cloned from a real person. Each card's voice brief
was condensed into a description (Monica's starts "a woman in her mid-thirties with a neutral
American accent, mid pitch, warm and clear"), and each design call returned three takes of that
seat's introduction line. I listened and picked one take per seat, and that voice was saved to the
account. A rule from the start was that every seat gets its own voice, audibly different from every
other, so a listener can tell who's talking without captions.

<figure class="scene scene-image" data-scene="voice-selection"><img src="/assets/harness/voice-selection-v02-1056.webp" srcset="/assets/harness/voice-selection-v02-528.webp 528w, /assets/harness/voice-selection-v02-1056.webp 1056w" sizes="(max-width:799px) calc(100vw - 2.5rem), 42rem" width="1056" height="708" loading="lazy" decoding="async" alt="Theater metaphor: a producer listens through headphones while selecting one of three physical voice-audition cards marked with abstract sound waves." /><figcaption><strong>Choosing a voice</strong>I listen to the candidates and choose a voice that stays distinct from the rest of the cast. <span class="illustration-label">AI-generated theater illustration.</span></figcaption></figure>

<section class="audio-exhibit voice-auditions" aria-labelledby="voice-exhibit-title"><h4 id="voice-exhibit-title">Hear Sarah’s voice candidates</h4><p>The same words in three candidates from her final design round. These voices are synthetic.</p><div class="voice-take"><div class="voice-take-label"><strong id="voice-candidate-1">Candidate 1</strong><span>5.9 seconds</span></div><audio controls preload="none" aria-labelledby="voice-candidate-1" src="/assets/harness/audio/sarah-candidate-1.mp3"><a href="/assets/harness/audio/sarah-candidate-1.mp3">Download Candidate 1</a></audio></div><div class="voice-take"><div class="voice-take-label"><strong id="voice-candidate-2">Candidate 2</strong><span>5.5 seconds</span></div><audio controls preload="none" aria-labelledby="voice-candidate-2" src="/assets/harness/audio/sarah-candidate-2.mp3"><a href="/assets/harness/audio/sarah-candidate-2.mp3">Download Candidate 2</a></audio></div><div class="voice-take"><div class="voice-take-label"><strong id="voice-candidate-3">Candidate 3</strong><span class="voice-selected">Selected for the show</span><span>5.3 seconds</span></div><audio controls preload="none" aria-labelledby="voice-candidate-3" src="/assets/harness/audio/sarah-candidate-3.mp3"><a href="/assets/harness/audio/sarah-candidate-3.mp3">Download Candidate 3</a></audio></div><p class="voice-transcript"><strong>Shared transcript</strong> “Here&#x27;s the test I&#x27;d want. Take an unprotected agent as the baseline, then add a lock…”</p><p>I preferred candidate 1 on its own, but chose candidate 3 after hearing her beside Monica: “more distinct from Monica and still good.”</p><details><summary>Hear the finalists after Monica</summary><p>Monica’s question, then the same Sarah excerpt. The comparison makes the contrast between their voices audible.</p><div class="voice-take"><div class="voice-take-label"><strong id="voice-context-1">Monica, then candidate 1</strong><span>15.9 seconds</span></div><audio controls preload="none" aria-labelledby="voice-context-1" src="/assets/harness/audio/monica-then-sarah-1.mp3"><a href="/assets/harness/audio/monica-then-sarah-1.mp3">Download Monica, then candidate 1</a></audio></div><div class="voice-take"><div class="voice-take-label"><strong id="voice-context-3">Monica, then candidate 3</strong><span>15.3 seconds</span></div><audio controls preload="none" aria-labelledby="voice-context-3" src="/assets/harness/audio/monica-then-sarah-3.mp3"><a href="/assets/harness/audio/monica-then-sarah-3.mp3">Download Monica, then candidate 3</a></audio></div><p class="voice-transcript"><strong>Monica</strong> “…whether people understand the protections or just click past them. Sarah, what evidence would show that a locked boundary protects us better than another instruction to behave?”</p><p class="voice-transcript"><strong>Sarah</strong> “Here&#x27;s the test I&#x27;d want. Take an unprotected agent as the baseline, then add a lock…”</p></details></section>

> **Exhibit 4 · Sarah's voice: three design rounds, then a choice beside Monica**  
> Made by: ElevenLabs Voice Design; comparison clips assembled by code  
> Checked by: code checks distinct voice IDs; pitch estimates are approximate  
> Approved: me, round 3 take 3, November 22, 2026  
> Source: `config/voices.yaml`, Sarah notes; `episodes/ep01/voice-redesign/README.md`; November 22 Sarah voice and A/B manifests
>
> Round 1: "unhurried, contemplative" produced a voice I found too slow. I dropped "unhurried" from her card.
>
> Round 2: a natural pace, but the resulting episode voice sounded a little robotic to me.
>
> Round 3: varied intonation, heard immediately after Monica. I preferred take 1 alone, then chose take 3 in context: "more distinct from Monica and still good." Its median pitch was about 3.6 semitones below Monica's in the short samples.
>
> Listen to [Sarah as aired in S1 E4 at 2:02](https://www.youtube.com/watch?v=30jJjZ_RTC8&t=122s). That is the finished voice in an episode. Compare the candidate excerpts above, or hear the finalists after Monica.

Before a line reaches a voice, a pronunciation file respells names and odd words, so the contact
address is sent as "the horse and the harness at gmail dot com" rather than one unreadable word. I
kept that file in the repo
rather than in ElevenLabs' own pronunciation dictionaries, so there's one copy to keep in step, and
it should carry over to another engine if I ever switch.

Edward's wardrobe is a separate example of a choice I kept: his sheet came back in a brown leather
jacket and a checked shirt, different from the brief. I approved it as received. His preserved
sheet and selected badged headshot are recorded in `assets/cast/edward/README.md`.

What code checked in casting:

- No two seats share a voice ID, the provider's identifier for a saved design, checked before money is spent on rendering.
- Each headshot's badge position and clearance inside the circle are measured and recorded, and every
  derivative traces to an original by its fingerprint and geometry.
- A seat's lane comes from its card's own field, never from a model.

What I judged myself:

- Every field in each card, with its decision date.
- Every character sheet as it came back, and later which cleaned-up version of each headshot to use.
- One take per voice by ear, and two redesigns for Sarah.

What went wrong in casting:

Sarah's first voice, built from "unhurried, contemplative" in her card, was too slow. The second,
asked for a natural pace, sounded a little robotic to me. The third asked for varied intonation, and
I chose its take by hearing it right after Monica's; it sits about three and a half semitones below
hers. After the first round I also dropped "unhurried" from her card, since the card was what had
produced the slow voice.

The first six headshots had inconsistent backgrounds and gray rectangular edges against white.
The fix was a mask for each person and a shared pure-white background, with the face, hair and
clothes untouched, and the earlier versions kept. Katie's hair took several more rounds of refinement.

Luis ran his sentences together: his median pause was 0.17 seconds against
0.40 to 0.60 for the others. Since each line is sent as text, the fix was an audio
pause tag between his sentences rather than a new voice.

And the voice model can't be pinned. ElevenLabs' `eleven_v3` has no dated version, and it does not
read a line the same way twice, so a take I've approved by ear is kept as a file and never
rendered again. That one decision shapes much of the audio work on the every-episode page.

## The look and sound of the show

Everything a listener or viewer hears or sees in every episode, apart from the speakers, was made once:
an intro and an outro, the panel backdrop, the logo and the AI badges. The rule was one fixed asset
each, never one per episode, the way a theater's house music and curtain bell are the same every
night, which is how the audience knows the show is starting. Making them per episode would have
cost credits every time, sounded different every time, and needed a license record for each.

### The intro and outro

The idea came first, and it's the show's title as a sound: a horse being harnessed to work, and a
banjo for "the frontier," which means both the edge of AI and the old West. Before generating
anything, a written critique reshaped it. Hoofbeats fading away sound like leaving, wrong for an
opening. Leather straps are hard to recognize by ear without a picture. Heavy chains suggest "AI in
chains," a stronger statement than the show makes. And a banjo alone can tip into comedy, so the
prompt asked for a soft synth pad underneath, old instrument and new sound together.

The sounds came from ElevenLabs' sound-effect and music generators, through the same key as the
voices. The final intro is 10.5 seconds: a snort, a strap cinched through a buckle, then the banjo
phrase. The outro is the intro in reverse, with the banjo slowed to 85%. Each prompt is kept word
for word beside the files.

> **Exhibit 5 · the 10.5-second intro and its banjo brief**  
> Made by: ElevenLabs sound and music generation, mixed by code  
> Checked by: approved intro measured at −16.4 LUFS  
> Approved: me, by ear, November 21, 2026  
> Source: `assets/audio/README.md`; `assets/audio/intro.mp3`
>
> Prompt excerpt: "A warm, curious melodic phrase played on a five-string banjo: bright, twangy, plucked banjo tone with fingerpicked rolls, clearly a banjo and not a guitar. A soft modern synth pad underneath."
>
> The approved sequence is a snort, a strap cinched through a buckle, then the banjo. The source README preserves the full prompts. Listen at the [start of S1 E4](https://www.youtube.com/watch?v=30jJjZ_RTC8).

How they're played was also decided once, by ear, and is now settings in a file. Monica comes in at
8.0 seconds over the intro's tail, the way a radio host talks up to the end of the music. The snort
is softened in the mix, because straight out of silence it was as loud as the banjo's peak. And a
cut of the intro's banjo, from 4.75 to 8.5 seconds, is a bumper after the host's standard opening,
chosen over five rounds of listening to where it should start.

> **Exhibit 6 · the opening timing, beside the settings that produce it**  
> Made by: code reads the approved edit settings  
> Checked by: timings come from `config/edit.yaml`  
> Approved: me, by ear on ep00 draft 2, November 21, 2026  
> Source: `config/edit.yaml`, intro; `docs/architecture/episode-edit.md`
>
> ```text
> 0.0 s   intro starts
> 0.1 s   end of opening fade
> 1.2 s   snort attenuation starts easing back to full
> 1.6 s   full gain restored
> 8.0 s   Monica enters over the intro's tail
> 10.5 s  intro asset ends
> ```
>
> The snort gain is 0.355, about 9 dB down. This is a settings timeline, not a measured waveform. A waveform image still needs to be drawn from an approved episode mix for the site.

### The backdrop, the logo and the badges

The video's backdrop is a barn scene generated in Higgsfield: an empty work harness on a fence post,
a lantern, and an old plow on straw. Through the door are plowed furrows, transmission towers
and a data center on the horizon. It has no text, since code draws every word on the frame, and no
violet, which is reserved for the halo around whoever is speaking. Code dims it the same way every
time, to 55% color and 55% brightness, so the panel stays the brightest thing on stage, the way a
painted backdrop is lit below the actors.

> **Exhibit 7 · the backdrop beside Sarah speaking in S1 E4**  
> Made by: Higgsfield for the backdrop; code for the episode frame  
> Checked by: speaker and file checks recorded with the approved episode  
> Approved: me, backdrop November 23; S1 E4 picture November 29, 2026  
> Source: `assets/video/backdrop-v01-1920.png`; `episodes/ep04/approved/record.json`; approved MP4 in Drive
>
> Display pair: the undimmed backdrop beside the [S1 E4 frame at 2:05](https://www.youtube.com/watch?v=30jJjZ_RTC8&t=125s), with Sarah lit.
>
> The site image should be extracted at 125 seconds from the approved MP4, after matching its recorded fingerprint. Keep Sarah's AI badge in the frame. Suggested alt text: Sarah is lit in color with a violet halo; the other panelists are dimmed against the barn backdrop.

The logo isn't generated at all. A script draws it: the horse forms an A, and a tilted serif I is
its harness. The AI badges on the headshots are a small vector file, applied by code.

> **Exhibit 8 · the primary logo beside the one-color version**  
> Made by: `build_logo.py`  
> Checked by: geometry recorded in `geometry-validation.json`  
> Approved: me, restored draft 4, November 17, 2026  
> Source: `assets/logo/README.md` and its SVG masters
>
> Display pair: `horse-and-the-harness-primary.svg` beside `horse-and-the-harness-mono.svg`.
>
> The horse forms an A; a tilted, outlined serif I acts as its harness. Suggested alt text: A horse shaped like the letter A beside a tilted serif I, forming AI. The primary version uses a dark-green horse and brighter-green harness; the alternative uses one ink color.

What code checked in look and sound:

- The backdrop's SHA-256, at the start of every run and before any paid call.
- Every frame and mix setting comes from one settings file, so one episode shouldn't drift from
  another.

What I judged myself:

- Each sound take by ear, and each timing in the mix.
- The backdrop and logo by eye.

What went wrong in look and sound:

The first generation run failed with `401`, because the ElevenLabs key had been scoped to voices
only. Replacing the key left the running container using its old value. Environment variables are read
at startup, so starting a new session fixed it. The first
foley, recorded sound effects, sounded like static. Generating each one in its own pass fixed it,
like recording one prop at a time. One-pass leveling missed the target on clips this short, measuring about −18 rather than −16 LUFS
(loudness units relative to full scale). The mix now measures first and then applies the adjustment. And a first try at keeping props out
from behind faces zoomed the backdrop 12%, which made the collar's brass hames stick up above
Monica's halo like horns. A shadow pool behind each seat replaced it.

## The channel

YouTube is a different kind of provider from the others. OpenRouter and ElevenLabs take a key I
paste into a file, but YouTube acts as my channel, so it needs my sign-in. It works through OAuth,
the sign-in standard where I approve access once in a browser and Google issues a long-lived
refresh token. Each upload trades that for an access token good for about an hour. The uploader's
own analogy is a stage door: the theater issues the crew a pass once, and each night the door swaps
it for a dated wristband. Compared with `hello-llm`, it's still an encrypted web request carrying a token, a credential, in its header. Where the match breaks, the token renews itself, and a video is too big for one request, so
it goes up in pieces.

The one-time setup was a Google Cloud project with an OAuth app in Testing mode, the show's own
Gmail as its test user, and two permissions: one to upload, and a broader one the captions, thumbnail and playlist
need. Originally, the client ID and
secret lived in a file on my Mac, with the refresh token outside the repo. For S1 E4, we configured
the Codex cloud environment with the secrets the uploader needs. That episode's private upload
ran there, using the channel authorization without involving my laptop. The credentials stay out
of git and the production records; the initial sign-in still requires my authorization. The uploader
uses Python's standard library, with no Google packages. I created the podcast playlist myself in
YouTube Studio, with the logo, and its description is recorded in the repo and checked like
everything else. YouTube's own limits, read once from its help pages (100 characters for a title,
at most 3 hashtags shown, a minimum of three chapters), are written into a shared settings file that
every listing is checked against.

> **Exhibit 9 · the cloud upload and my release decision**  
> Made by: code for upload and verification; diagram from the production records  
> Checked by: file fingerprints before upload; authenticated YouTube readback afterward  
> Approved: me, S1 E4 media and release, November 29, 2026; diagram pending review  
> Source: `exports/2026-11-29-harness-build-diagram-draft.md`; `episodes/ep04/publish/youtube-upload.json` and `youtube-verification.json`
>
> ```text
> Private Drive → cloud runtime: approved media
> GitHub → cloud runtime: listing and file fingerprints
> Cloud secret settings → uploader: channel authorization
> Uploader → YouTube: Private upload
> Me → YouTube Studio: make public
> YouTube API → GitHub: verification record
> ```
>
> [S1 E4 is public](https://youtu.be/30jJjZ_RTC8). Its original Private upload status remains in the receipt. The diagram page explains this route; the older Mac swimlane records the earlier setup.

Before going public I checked the licenses: ElevenLabs' and Higgsfield's paid plans allow YouTube
for the voices, music, sound effects and art, and Google's terms cover the backdrop's image model.
One question stays open before a podcast feed, which is whether "streaming distribution" of the
music is allowed on my ElevenLabs plan.

What code checked on the channel:

- Every listing against YouTube's limits, and the playlist's description checked with its record.
- No token, key or request header is ever printed or logged.

What I judged myself:

- The license terms, read on the day, and the channel's setup in Studio.

What went wrong on the channel:

The first sign-in failed with `403: access_denied`, because the browser chose my personal Google
identity rather than the show's test account. Testing mode also expires the refresh token after
seven days, so a sign-in older than that fails with `invalid_grant` and is simply done again. The
first episode with sources had its links flagged red, because making them clickable needs
YouTube's identity verification. That episode stayed Private
for two days while it cleared. On the way I learned not to press the description editor's Verify
button to check the status, since each click looked like a fresh submission, and YouTube allows two
tries before a 30-day wait. If I were starting another channel, I'd verify it before its first episode with links.
