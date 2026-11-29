# Where an episode runs

S1 E4 was produced and released without my laptop. This diagram follows the cloud route that
worked for that episode, with my decisions alongside the steps they authorize. A box is a place
where work happens or records live; an approval is a decision I make while reviewing that work.
The YouTube API is its software interface; credentials authorize the uploader to act as the channel.

<figure class="scene wide" data-scene="technical-rehearsal"><div class="scene-canvas"><span class="scene-number">Scene 06 / Theater production</span><svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/><path d="M110 90h380v210H110zM110 90l55 40v170m325-210-55 40v170M110 300h380" fill="none" stroke="currentColor"/><path d="M300 95l-65 195h130z" fill="currentColor" opacity=".09"/><circle cx="300" cy="200" r="18" fill="none" stroke="currentColor"/><path d="M276 270v-25q24-25 48 0v25M210 315h180l20 25H190z" fill="none" stroke="currentColor"/></svg><span class="scene-status">Illustration placeholder · technical-rehearsal</span></div><figcaption><strong>Technical rehearsal</strong>The cue sheet keeps sound, speaker lighting and captions aligned.</figcaption></figure>



```text
ME                             CODEX CLOUD                       CONNECTED SERVICES
                               repository and Python runtime
Choose topic and panel ------> Load cards and prior memory <---- GitHub: text and records
                               Write research requests <------> OpenRouter: model calls
Approve research spend ------> Research dossiers <-------------> OpenRouter: web search
Review dossiers -------------> Green room, map and follow-ups <-> OpenRouter
Approve follow-ups ----------> Generate script <---------------> OpenRouter
Review script and fact sheet
Approve script --------------> Record memory <-----------------> OpenRouter: reflections
                               Render new voice clips <--------> ElevenLabs
                               Mix MP3; transcribe to check <---> ElevenLabs: transcription
Listen; approve final MP3 ----> Render MP4 and captions
Watch; approve picture ------> Preserve approved media --------> Private Google Drive
                               Record paths and fingerprints --> GitHub
Approve listing and thumbnail
                               Retrieve approved media <-------- Private Google Drive
                               Check hashes, listing, air order
                               Upload approved files ----------> YouTube: Private
Review in YouTube Studio
Make public ---------------------------------------------------> YouTube: Public
                               Verify release <----------------- YouTube API
                               File upload/release records ----> GitHub
```

The runtime, the machine executing the code, is Codex Cloud. Calls to the model and voice providers leave that
machine, as do media transfers to Drive and the upload to YouTube. My review can happen away from
the machine doing the work. The five graph pauses are described on the machinery page; approving
the MP3 before rendering the MP4 is an additional stop in the production procedure.

Media and credentials take different paths.

```text
Private Drive ── approved MP4, captions, thumbnail ──> Cloud runtime ──> YouTube
GitHub ──────── approved file hashes and listing ───>      │
Cloud secret settings ── channel credentials ──────>      │
                                                        └── upload receipt → GitHub
```

The cloud environment holds the credentials the uploader needs, outside git and the episode
records. The initial browser sign-in authorizes the channel access; later uploads can use that
authorization from the cloud. A credential does not decide whether an episode is ready to air.
The uploader checks the approved files and uploads privately, and I make the public-release decision.

Earlier episodes used my Mac for the YouTube upload and for files too large for the connector we
were using. Codex's Drive connector handled S1 E4's media directly, including a 73.5 MB draft MP4.
That removes the transfer handoff, while each approved copy still has to match its recorded fingerprint.

The release records provide the evidence for this route.

[S1 E4 is public](https://youtu.be/30jJjZ_RTC8). Its upload receipt records the cloud route and
the initial Private status. The verification record checks the listing, English captions,
thumbnail and playlist, then records the later public-release readback after I made it live.

> **Exhibit · S1 E4's cloud upload and public-release checks**  
> Made by: the uploader and verification steps, with public release by me  
> Checked by: file fingerprints before upload; authenticated YouTube API readback afterward  
> Approved: media, listing and thumbnail by me; public release by me, 2026-11-29  
> Source: `episodes/ep04/publish/youtube-upload.json` and `youtube-verification.json`; production notes and approved media records in the show repo

The interactive graph board remains the companion for inspecting individual nodes and routes.
The older Mac upload swimlane is part of the build history; this page shows where S1 E4 actually ran.

What code checked:

- Approved file fingerprints, listing constraints and earlier releases before upload.
- YouTube's returned channel, metadata and processing status, then public visibility after my release.

What I judged myself:

- Research, script and fact-sheet flags, final sound, picture, listing and thumbnail.
- Whether to make the private upload public.

What still depends on the runtime:

The checkpoint, the run's saved state in a SQLite database file, belongs to the machine running the episode. It can support a later process
there, but replacing that environment may lose it unless it is preserved separately. This episode
also doesn't establish scheduled operation or prove that credentials survive replacement of the cloud environment.
