# Every episode: the run

The cast is made, the stage is built, and now a topic comes in. Everything on this page happens again
for every episode: research, the green room and the script, season memory, the voices and the edit,
the picture, and publishing. I'll follow one panelist through the latest episode, S1 E4, *The click:
what does an approval actually prove?* She's Sarah, the panel's scientist, whose research lane is papers,
benchmarks and evaluation reports, and S1 E4 is her third episode on air.

<figure class="scene " data-scene="dramaturg-research"><div class="scene-canvas"><span class="scene-number">Scene 02 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><path d="M130 235h340m-310 0v70m280-70v70M170 135h90v75h-90zM280 155h70v55h-70zM370 115h60v95h-60z" fill="none" stroke="currentColor"/><path d="M182 155h65m-65 15h50m-50 15h60M290 175h45m-45 15h35M382 138h35m-35 15h30" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · dramaturg-research</span></div><figcaption><strong>The dramaturg&#x27;s research</strong>Each panelist&#x27;s questions lead to a separate research dossier.</figcaption></figure>



It also shows how memory can lead to a new topic. At the end of S1 E3, Sarah's model wrote a reflection naming a trial she wanted to see next.
It would compare approvals showing the consequences before the click with bare prompts. Two of her
colleagues named the same gap. That note became the topic of S1 E4, so before any research started,
she walked in with this:

> **Exhibit 1 · Sarah's working memory, as her model read it for S1 E4**  
> Made by: code, rebuilt from her ledger, relationships and reflections before the booking; never edited by hand  
> Checked by: code: it refuses a memory that holds an episode airing after S1 E4  
> Approved: n/a (it holds only what was said aloud, plus her own reflections)  
> Source: `memory.py working_text("Sarah", before="ep04")`, rebuilt without writing to live memory; `memory/sarah/ledger.md` and `reflection.md`, ep02 and ep01 only. Excerpts below retain the S1 E1 summary and S1 E3 next-time note.
>
> The episode asked whether capability and faithfulness live in the horse or the harness. Luis argued that harnesses are scar tissue and Jack countered that permissions and responsibility don't retire, and I held the middle with the numbers. My clearest exchange was with Nadia, where I pressed for a second held-out harness and she named multi-hour software builds. We ended with an agreed test design and no one able to split credit, since nobody has compared at equal training cost.
> 
> I want to find out whether anyone has run an adaptive attack on a structural defense, and what it cost in utility. I'd also like a trial that compares users who see the consequence before the click with users who see a bare prompt.

<figure class="process-diagram" data-diagram="memory-loop"><figcaption><span class="diagram-label">Implementation diagram · adapted from Figure 4</span><strong>Memory returns to the next booking</strong></figcaption><svg class="diagram-wide" viewBox="0 0 630 470" role="img" aria-labelledby="memory-loop-wide-title memory-loop-wide-desc"><title id="memory-loop-wide-title">Memory returns to the next booking</title><desc id="memory-loop-wide-desc">The ledger, relationship notes and model-written reflection feed rebuilt working memory. Code excludes episodes that air later than the booking. Memory informs the next request, memo and lines, then the episode adds new records. The manually edited character card remains separate.</desc><defs><marker id="arrow-memory-loop-wide" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><g class="process-node"><rect x="5" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="17" y="26">COPIED BY CODE</text><text class="process-title" x="17" y="50">Ledger</text><text class="process-detail" x="17" y="70">Words said aloud</text></g><path class="process-arrow " d="M100 108V145H315V175" marker-end="url(#arrow-memory-loop-wide)"/><g class="process-node"><rect x="220" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="232" y="26">RECORDED BY CODE</text><text class="process-title" x="232" y="50">Relationships</text><text class="process-detail" x="232" y="70">Exchanges with colleagues</text></g><path class="process-arrow " d="M315 108V145H315V175" marker-end="url(#arrow-memory-loop-wide)"/><g class="process-node"><rect x="435" y="8" width="190" height="100" rx="6"/><text class="process-kind" x="447" y="26">WRITTEN BY HER MODEL</text><text class="process-title" x="447" y="50">Reflection</text><text class="process-detail" x="447" y="70">What changed; next time</text></g><path class="process-arrow " d="M530 108V145H315V175" marker-end="url(#arrow-memory-loop-wide)"/><g class="process-node"><rect x="185" y="177" width="260" height="100" rx="6"/><text class="process-kind" x="197" y="195">CODE: CHECK AIR ORDER</text><text class="process-title" x="197" y="219">Working memory</text><text class="process-detail" x="197" y="239">Rebuilt before booking</text></g><path class="process-arrow " d="M315 277V315" marker-end="url(#arrow-memory-loop-wide)"/><g class="process-node"><rect x="185" y="317" width="260" height="100" rx="6"/><text class="process-kind" x="197" y="335">CARD REMAINS SEPARATE</text><text class="process-title" x="197" y="359">Next episode</text><text class="process-detail" x="197" y="379">Request · memo · lines</text></g><path class="process-arrow return-arrow" d="M315 417V441H3V145H93V110" marker-end="url(#arrow-memory-loop-wide)"/><text class="process-note" x="315" y="463" text-anchor="middle">After the episode, new records feed the next booking.</text></svg><svg class="diagram-mobile" viewBox="0 0 280 690" role="img" aria-labelledby="memory-loop-mobile-title memory-loop-mobile-desc"><title id="memory-loop-mobile-title">Memory returns to the next booking</title><desc id="memory-loop-mobile-desc">The ledger, relationship notes and model-written reflection feed rebuilt working memory. Code excludes episodes that air later than the booking. Memory informs the next request, memo and lines, then the episode adds new records. The manually edited character card remains separate.</desc><defs><marker id="arrow-memory-loop-mobile" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs><g class="process-node"><rect x="38" y="12" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="30">COPIED BY CODE</text><text class="process-title" x="50" y="54">Ledger</text><text class="process-detail" x="50" y="74">Words said aloud</text></g><path class="process-arrow " d="M38 62H18V422H36" marker-end="url(#arrow-memory-loop-mobile)"/><g class="process-node"><rect x="38" y="132" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="150">RECORDED BY CODE</text><text class="process-title" x="50" y="174">Relationships</text><text class="process-detail" x="50" y="194">Exchanges with colleagues</text></g><path class="process-arrow " d="M38 182H18V422H36" marker-end="url(#arrow-memory-loop-mobile)"/><g class="process-node"><rect x="38" y="252" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="270">WRITTEN BY HER MODEL</text><text class="process-title" x="50" y="294">Reflection</text><text class="process-detail" x="50" y="314">What changed; next time</text></g><path class="process-arrow " d="M38 302H18V422H36" marker-end="url(#arrow-memory-loop-mobile)"/><g class="process-node"><rect x="38" y="372" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="390">CODE: CHECK AIR ORDER</text><text class="process-title" x="50" y="414">Working memory</text><text class="process-detail" x="50" y="434">Rebuilt before booking</text></g><path class="process-arrow " d="M151 472V500" marker-end="url(#arrow-memory-loop-mobile)"/><g class="process-node"><rect x="38" y="502" width="226" height="100" rx="6"/><text class="process-kind" x="50" y="520">CARD REMAINS SEPARATE</text><text class="process-title" x="50" y="544">Next episode</text><text class="process-detail" x="50" y="564">Request · memo · lines</text></g><path class="process-arrow return-arrow" d="M151 602V630H4V62H16" marker-end="url(#arrow-memory-loop-mobile)"/><text class="process-note" x="30" y="664">After the episode, new records return.</text></svg><p class="diagram-caption">Earlier episodes become context for the next booking. The last is retained in full, recent ones summarized and older ones reduced to positions held or changed.</p><p class="diagram-source">Source: Cast-Led Episode Pipeline, figure 4; redrawn for these S1 E4 pages. Diagram of the process, rather than a recorded run output.</p></figure>

## Research and dossiers

Each booked panelist's own model writes a research request from its card, its memory of prior
episodes it participated in, and the topic: its questions, its lane, the strongest case against its
own view, and what would change its mind. Where its memory says it meant to look into something next
time, or couldn't answer a colleague's point last time, that shapes the questions. Monica's request
covers common misconceptions only, since she asks and doesn't research.

> **Exhibit 2 · the line that started S1 E4, and the request that grew from it**  
> Made by: Sarah's model (the S1 E3 reflection), then her model again (the S1 E4 request)  
> Checked by: code: the request has the required sections and question IDs  
> Approved: me, at the research-spend pause  
> Source: `memory/sarah/reflection.md` (ep01, "Next time"); `ideas/approval-click.md`; `drafts/ep04/research-requests/sarah.md`, Q4.
>
> Reflection: I want to find out whether anyone has run an adaptive attack on a structural defense, and what it cost in utility. I'd also like a trial that compares users who see the consequence before the click with users who see a bare prompt.
>
> Request: Q4. Is there a randomized comparison of a bare approval prompt against one showing the affected data and consequences, including a real recovery window, before a destructive action? This is the proposal Daniel raised and I called untested. If no study matches exactly, define the missing comparison: arms, population, and outcomes (harm prevented, work blocked, time cost).

The research step, which I call the dramaturg, answers each request with web searches through
OpenRouter's search tool, inside one model call. It writes one dossier per panelist, and every claim
in it is an exact quote with its web address, publication date, and a primary or secondary source label. Where it searched and found nothing, it says so rather than filling the gap. The search
results come back with the answer, and they're saved beside the dossier. I think of them as a till
roll, the receipt a shop keeps of everything that went through the register.

Then the run pauses for me twice. First I read the requests and approve the spend. Then I read each
draft dossier. I can approve it, strike material that fails the check, or ask for a smaller search
on unanswered questions, worded differently from those already tried. Code only ever removes or moves material in a strike, never writes research.

> **Exhibit 3 · one quote from Sarah's S1 E4 dossier, and the check's row for it**  
> Made by: the research step, from OpenRouter web search  
> Checked by: `check_dossier.py`: the quote is found in the saved search results  
> Approved: me, `--approve-dossiers`  
> Source: `inputs/ep04/dossiers/sarah.md`, Q4-C4, and its citation record; `drafts/ep04/checks.json`, Sarah Q4.
>
> - [Q4-C4] "Participants approved 29 of 120 unsafe requests with CCL and 39 of 120 with the chronological log, a raw difference of 8.3 points. After adjustment, the difference was $-7.9$ points (95% CrI $[-19.7,3.8]$, odds ratio 0.61 $[0.29,1.27]$)." <https://arxiv.org/html/2611.28454> (2026-11, primary) Note: C3 vs C2 holds facts constant. The interval includes no effect, so the consequence statement alone is not shown to help.
>
> Check row: `Q4 | partly | 6 | 6 verified`. Quote verification checks the words; the question remains partly answered because the precise deletion-and-recovery experiment was not found.

What went wrong in research: a JSON schema, a required structure for returned data, that I asked for was silently ignored once search was on, so
the dossier stays Markdown, plain text with formatting marks, and code checks its shape. A limit called `max_tool_calls` counted steps,
not searches, and never stopped them; a cap on total results held. And in S1 E2,
five quotes failed the check because they weren't quite the source's words. I had them corrected to
the exact words rather than loosening the check.

<figure class="scene " data-scene="green-room"><div class="scene-canvas"><span class="scene-number">Scene 03 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><ellipse cx="300" cy="210" rx="165" ry="58" fill="currentColor" opacity=".08"/><ellipse cx="300" cy="210" rx="165" ry="58" fill="none" stroke="currentColor"/><path d="M200 260v48m200-48v48M265 190l40-15 40 15-40 15zM275 225l35-12 32 10-35 13z" fill="none" stroke="currentColor"/><circle cx="160" cy="160" r="18" fill="none" stroke="currentColor"/><path d="M136 215q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="250" cy="115" r="18" fill="none" stroke="currentColor"/><path d="M226 170q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="355" cy="115" r="18" fill="none" stroke="currentColor"/><path d="M331 170q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="440" cy="160" r="18" fill="none" stroke="currentColor"/><path d="M416 215q0-30 24-30t24 30" fill="none" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · green-room</span></div><figcaption><strong>The green room</strong>Panelists share their positions while keeping their underlying research separate.</figcaption></figure>

## The green room and the script

Once the dossiers pass, each panelist writes a position memo from its own research and memory.
Panelists then see each other's positions but never each other's research. One call with no
character turns the memos into a disagreement map: each seat's position, where they agree, where
they clash. A panelist can file up to two follow-up requests, each naming the map line it answers.
The director rules on each one, with a one-line reason, and approves only what sits in the
requester's lane and isn't already covered. Approved follow-ups are searched within a budget I set,
and I see the rulings at one more pause.

<figure class="scene " data-scene="table-read"><div class="scene-canvas"><span class="scene-number">Scene 04 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><ellipse cx="300" cy="210" rx="165" ry="58" fill="currentColor" opacity=".08"/><ellipse cx="300" cy="210" rx="165" ry="58" fill="none" stroke="currentColor"/><path d="M200 260v48m200-48v48M265 190l40-15 40 15-40 15zM275 225l35-12 32 10-35 13z" fill="none" stroke="currentColor"/><circle cx="160" cy="160" r="18" fill="none" stroke="currentColor"/><path d="M136 215q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="250" cy="115" r="18" fill="none" stroke="currentColor"/><path d="M226 170q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="355" cy="115" r="18" fill="none" stroke="currentColor"/><path d="M331 170q0-30 24-30t24 30" fill="none" stroke="currentColor"/><circle cx="440" cy="160" r="18" fill="none" stroke="currentColor"/><path d="M416 215q0-30 24-30t24 30" fill="none" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · table-read</span></div><figcaption><strong>The table read</strong>The director cues the next speaker; each panelist writes its own response.</figcaption></figure>

Then the script. The director picks each next speaker and gives a short cue about why (e.g. answer
Iryna's question about accountability). The chosen panelist's model writes its own line, from its
card, its dossier, the map and the script so far. Each panelist runs on a different provider's
model, and none is told which. A seat's call never carries tools. Monica opens, closes, and never
lets more than four panel turns pass without her.

> **Exhibit 4 · the director's cue to Sarah, and the line she wrote from it**  
> Made by: the director's model, then Sarah's  
> Checked by: the script checks: length, Monica's presence, jargon, repeats, greetings; her claims traced in the fact sheet  
> Approved: me, at the script pause  
> Source: `episodes/ep04/draft1/run-log.txt`, turn 4 cue; `episodes/ep04/approved/script.md`, turn 4; `publish/fact-sheet.md`, turn 4. The aired line includes my script-pause edits.
>
> Cue: Daniel just cited a specific lab test (55% to 24% unsafe approvals) as support for his proposal, so check what that study actually measured, whether it included a recovery window or destructive tasks, and what it says about blocked useful work and attention cost, since 'obvious' isn't 'measured'.
>
> Hi, everyone. Daniel, that's a real study, so let me say what it did. It was a small, unpaid group of eighty volunteers, twenty per version, and the authors say the analysis was exploratory. The scenarios were policy violations in email, documents and purchasing. Nothing was deleted, and there was no recovery window.
> 
> Your own number also has a catch. Most of that drop came from adding information, not from the consequence sentence. Adding that sentence to a full event log moved unsafe approvals only from 39 of 120 to 29 of 120, and that difference could be chance. Compared with the conventional prompt, the consequence version roughly doubled decision time, and legitimate approvals slipped from about 92% to 86%. Richer information helped in that test; the extra value of the consequence sentence, and your recovery proposal, remain open.

<figure class="scene " data-scene="directors-notes"><div class="scene-canvas"><span class="scene-number">Scene 05 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><path d="M130 235h340m-310 0v70m280-70v70M170 135h90v75h-90zM280 155h70v55h-70zM370 115h60v95h-60z" fill="none" stroke="currentColor"/><path d="M182 155h65m-65 15h50m-50 15h60M290 175h45m-45 15h35M382 138h35m-35 15h30" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · directors-notes</span></div><figcaption><strong>Notes and revision</strong>I review the script and listen to the takes, then decide what needs changing.</figcaption></figure>

At the script pause I read the whole draft with its warnings beside it, and ask for changes before I
approve it. In S1 E2 my edits ran from A to I, from plainer glosses to how a panelist hands off to a
colleague. This is also where the facts are checked: a fact sheet traces every factual claim in the
draft back to the approved dossier line it came from and flags any drift, and I decide each flag
before approving. No voice rendering has been paid for yet, so a fix here is a text edit. Words added later, by
a newly recorded line or a splice into an existing take, get a short pass of their own before I approve the audio.

What went wrong in the script: in the early runs the director did not choose Monica on its own, so the four-turn rule is
what keeps her on air. The director's cue shapes what a seat says, not only who speaks, probably more
than I'd like, so I watch for it. And in S1 E3, Sarah dismissed a colleague's claim as "not in my research." Every seat is now told
to ask the speaker by name for evidence. The fact check itself moved here.
For the first three episodes it ran after the audio and video, just before upload. A drift found
then could stand as aired, be corrected in the description, or be fixed with a paid take. Since S1 E4 it runs before any voice is paid for.

<figure class="scene " data-scene="memory-archive"><div class="scene-canvas"><span class="scene-number">Scene 08 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><path d="M120 100h360v190H120zM120 145h360m-240-45v190m120-190v190" fill="none" stroke="currentColor"/><rect x="145" y="165" width="70" height="90" rx="3" fill="currentColor" fill-opacity=".06" stroke="currentColor"/><circle cx="180" cy="195" r="12" fill="none" stroke="currentColor"/><path d="M160 235q20-35 40 0" fill="none" stroke="currentColor"/><rect x="265" y="165" width="70" height="90" rx="3" fill="currentColor" fill-opacity=".06" stroke="currentColor"/><circle cx="300" cy="195" r="12" fill="none" stroke="currentColor"/><path d="M280 235q20-35 40 0" fill="none" stroke="currentColor"/><rect x="385" y="165" width="70" height="90" rx="3" fill="currentColor" fill-opacity=".06" stroke="currentColor"/><circle cx="420" cy="195" r="12" fill="none" stroke="currentColor"/><path d="M400 235q20-35 40 0" fill="none" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · memory-archive</span></div><figcaption><strong>The memory archive</strong>What was said and reflected on becomes context for the next booking.</figcaption></figure>

## Season memory

After I approve the script, code copies what each panelist said aloud into its ledger, along with
its exchanges with each colleague. The panelist's own model then writes a reflection: its position,
what changed its mind, a summary, and what it wants next time. A check strikes any reflection line
holding a URL or a number nobody said aloud. Before the panelist's next booking, code rebuilds its
working memory from those files: the last episode in full, the two or three before it summarized,
older ones reduced to positions held and changed. That's the file in Exhibit 1. No model ever writes
to a card, so the character stays mine while the memory grows.

> **Exhibit 5 · Sarah's reflection after S1 E4, "Next time"**  
> Made by: Sarah's model, from the approved script  
> Checked by: code: no URL or figure that wasn't said aloud  
> Approved: n/a  
> Source: `memory/sarah/reflection.md`, ep04, "Next time."
>
> I want to know whether anyone has measured how often people override automatic blocks. Luis found no figures, and neither of us knows whether those overrides are careful or reflexive. I also want to press for the test design: how to score careful versus reflexive approvals when an approval rate alone can't tell them apart, and how to count useful work blocked and decision time alongside unwanted actions allowed. I should also remember to say plainly which numbers are vendor numbers.

What went wrong in memory: S1 E1 was recorded after S1 E3, before I settled the air order. So Sarah's
S1 E1 research asked a follow-up "on last episode," and Monica's first take called back to a discussion
listeners hadn't heard yet. When the order changed, that callback was re-recorded, and the code now
refuses a working memory that holds an episode airing later. Memory also over-delivered once: in a
draft of S1 E2, a panelist argued the same test in all three of her turns, because her memory handed it to her as
her standing position. Now code quotes a seat's earlier points back to it and cues a one-sentence
callback instead.

## Voices and the edit

Each approved line goes to its seat's voice in ElevenLabs, after the pronunciation file has respelled
any names. Each clip is saved under a fingerprint of its text and voice settings, so a rerun renders
only the lines that changed, and a reused clip is logged at no cost. Then `ffmpeg`, a command-line
audio and video tool, stitches the clips in order with short gaps and levels each line. It adds
the intro, bumper and outro and brings the episode to about −16 LUFS (loudness units relative to full scale), a common podcast target.

Then the episode is transcribed back to text by a speech-to-text model and compared with the script,
to catch dropped, added or misread words. I listen to the whole episode before approving the MP3. Since S1 E4, the next step waits for that
approval before rendering the MP4, which then gets its own picture review. A problem
I hear gets measured before it's fixed: a seat reading too fast is slowed or given longer breaks
between sentences, and a sentence heard as other words is reworded and spliced into the kept take.

> **Exhibit 6 · Sarah's line from Exhibit 4, as aired, with its transcript**  
> Made by: ElevenLabs, her designed voice  
> Checked by: the speech-to-text comparison  
> Approved: me, by ear  
> Source: [S1 E4, Sarah at 2:02](https://www.youtube.com/watch?v=30jJjZ_RTC8&t=122s), turn 4, 122.670–178.730 seconds in the approved edit. Use the transcript in Exhibit 4 beside the timed embed when building the site.

What went wrong in the audio: the voice model can't be pinned to a version, and its delivery varies between renders, so an approved take is kept as a file and never rendered again. In S1 E2, "It
isn't watts on the wall" was heard as other words; it became "It isn't power in the building," spliced
into the take already approved. And the speech-to-text check flags differences that are fine by ear,
like "September thirty" heard as "thirtieth," so I read its notes rather than letting it fail the run.

## The picture and captions

The video shows all booked headshots on the backdrop. It uses a still frame for each speaking seat,
lighting that portrait in full color with a violet halo and dimming the others. Nobody is lit during music. The timing
comes from the clip lengths, the way a lighting cue sheet is written from the script, so nothing has
to detect who is talking. The same timings write the captions file, with the script's exact words and
`[banjo music]` cues.

> **Exhibit 7 · an S1 E4 frame with Sarah lit**  
> Made by: code (Pillow draws the frame), from the approved headshots and backdrop  
> Checked by: code: the lit seat matches the script's speaker for every line; the MP4 ends within one frame of the MP3  
> Approved: me, MP3 first, then picture against that approved sound, 2026-11-29  
> Source: the approved ep04 MP4 in Drive, `Horse and Harness/episodes/ep04/approved/episode.mp4`, SHA-256 in `episodes/ep04/approved/record.json`. Use the Sarah shot at 125 seconds, during turn 4; [public video at that frame](https://www.youtube.com/watch?v=30jJjZ_RTC8&t=125s). Still extraction and the site image derivative remain site-build work.

What went wrong in the picture: the title is drawn into the frames, so when S1 E3 moved in the air
order, its approved video still said its old episode number and had to be rebuilt.

<figure class="scene " data-scene="performance-release"><div class="scene-canvas"><span class="scene-number">Scene 07 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><path d="M110 90h380v210H110zM110 90l55 40v170m325-210-55 40v170M110 300h380" fill="none" stroke="currentColor"/><path d="M300 95l-65 195h130z" fill="currentColor" opacity=".09"/><circle cx="300" cy="200" r="18" fill="none" stroke="currentColor"/><path d="M276 270v-25q24-25 48 0v25M210 315h180l20 25H190z" fill="none" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · performance-release</span></div><figcaption><strong>Performance and release</strong>The approved episode is uploaded privately; I decide when it becomes public.</figcaption></figure>

## Publishing

The YouTube listing is mostly assembled from records already in the repo. The chapters come from the
cue sheet's timings, with plain names I write. The source links come only from the approved dossiers.
The captions are the approved file, named by its Drive path and SHA-256, a fingerprint of the file's exact bytes. The title and description
open with a search phrase in the words a listener would type. A check fails the listing if it breaks
YouTube's limits, names a model, includes an internal episode code or the word "draft," or links
anything that isn't in an approved dossier. The source links come from the fact
sheet written at the script pause, so by upload every claim has already been traced. For S1 E1, the
last time it ran after the audio, 26 of 31 claims matched and I had to decide what to do about five
that drifted in words already recorded.

For S1 E4, the upload ran in Codex's cloud environment. Its Drive connector handled the large media
files, so there was no manual handoff to my Mac. The cloud runtime had the credentials needed to
act as the channel. Before uploading, it retrieved the media and matched each file's SHA-256 against the approval
record. The listing and earlier-release checks also had to pass.

It uploaded as Private, declared AI-generated content, and recorded the video ID against the
episode. The readback checked the channel, listing, thumbnail, English captions and playlist.
Then I made it public in YouTube Studio; a later readback from YouTube's software interface confirmed the release on
November 29, 2026. The upload's original Private status remains in its receipt as history.

> **Exhibit 8 · S1 E4's chapters and source links, beside the records they came from**  
> Made by: `youtube_pack.py`, from the cue sheet and the approved dossiers; chapter names by me  
> Checked by: `youtube_pack.py --check`  
> Approved: me, after reading the copy-and-paste sheet  
> Source: `episodes/ep04/publish/youtube.yaml` and `youtube.md`; upload and release verified in `youtube-upload.json` and `youtube-verification.json`.
>
> Public episode: https://youtu.be/30jJjZ_RTC8. Chapters and source-link excerpts below are taken from the approved listing.
>
> Chapter excerpt:
> 1:24 Show what the approval will do
> 2:02 What the eighty-person study actually tested
> 2:58 When execution checks and undo fail
>
> Source excerpt:
> - Approval interfaces: factual information and consequence summaries (November 2026 study): https://arxiv.org/abs/2611.28454
> - Claude Code compound-command report (March 2026; later comments report a fix): https://github.com/anthropics/claude-code/issues/36637
>
> The 2:02 chapter comes from Sarah's 122.670-second start in `approved/edit.json`. Its study link is the Q4 source in her approved dossier and the turn-4 fact-sheet trace.

What went wrong in publishing: the first episode with sources had its links flagged, because clickable
references need the channel's identity verification, so it waited two days as Private. And
the earliest approved files carried a hidden "Private test, not for publication" comment, harmless on
YouTube but a reason renders since then carry no such wording.

What code checked across the run:

- Dossier quotes match the saved search results; map lines omit source details.
- Seat calls carry no tools; memory respects the air order.
- The lit portrait matches the speaker; uploaded files match their approved fingerprints.

What I judged myself:

- The research spend, each dossier, the follow-up rulings, the script and its fact sheet's flags,
  the sound and picture, the listing, and the click that makes it public.
