"""Prepare ignored preview content from the private wiki exports. No network calls."""
from pathlib import Path
import argparse,re,html,json
from harness_diagrams import diagram
parser=argparse.ArgumentParser()
parser.add_argument('exports',type=Path)
args=parser.parse_args()
root=Path(__file__).resolve().parents[1]
dest=root/'.drafts'
dest.mkdir(exist_ok=True)
scene_assets=json.loads((root/'preview-content/harness-scenes.json').read_text())
scenes={
'episode-booking':('01','One recurring cast. A different panel for each topic.','Monica hosts this episode with Daniel, Sarah, Luis and Katie. Other recurring guests: Edward, Iryna, Jack, Nadia and Tariq.','cards'),
'casting-booking':('01','Creating the cast','Each character starts with a card, a character sheet and a voice I choose.','cards'),
'dramaturg-research':('02',"The dramaturg's research","Each panelist's questions lead to a separate research dossier.",'desk'),
'green-room':('03','The green room','Panelists share their positions while keeping their underlying research separate.','table'),
'table-read':('04','The table read','The director cues the next speaker; each panelist writes its own response.','table'),
'directors-notes':('05',"Notes and revision",'I review the script and listen to the takes, then decide what needs changing.','desk'),
'technical-rehearsal':('06','Technical rehearsal','The cue sheet keeps sound, speaker lighting and captions aligned.','lights'),
'performance-release':('07','Performance and release','The approved episode is uploaded privately; I decide when it becomes public.','lights'),
'memory-archive':('08',"Sarah's memory",'Her latest appearance stays detailed. Earlier episodes return as summaries and positions, ready to inform the next booking.','cards'),
}
def figure(key,wide=False):
 n,title,caption,kind=scenes[key]
 asset=scene_assets.get(key)
 if asset and asset.get('status') in ('approved','selected-for-preview'):
  full=f'<p><a href="{html.escape(asset["full"],quote=True)}">View full image</a></p>' if asset.get('full') else ''
  return f'<figure class="scene scene-image" data-scene="{key}"><img src="{html.escape(asset["src"],quote=True)}" srcset="{html.escape(asset["srcset"],quote=True)}" sizes="(max-width:799px) calc(100vw - 2.5rem), 42rem" width="{asset["width"]}" height="{asset["height"]}" loading="lazy" decoding="async" alt="{html.escape(asset["alt"],quote=True)}" /><figcaption><strong>{html.escape(title)}</strong>{html.escape(caption)}{full} <span class="illustration-label">AI-generated theater illustration.</span></figcaption></figure>'
 if kind=='table':
  drawing='<ellipse cx="300" cy="210" rx="165" ry="58" fill="currentColor" opacity=".08"/><ellipse cx="300" cy="210" rx="165" ry="58" fill="none" stroke="currentColor"/><path d="M200 260v48m200-48v48M265 190l40-15 40 15-40 15zM275 225l35-12 32 10-35 13z" fill="none" stroke="currentColor"/>'
  for x,y in [(160,160),(250,115),(355,115),(440,160)]:
   drawing+=f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="currentColor"/><path d="M{x-24} {y+55}q0-30 24-30t24 30" fill="none" stroke="currentColor"/>'
 elif kind=='lights':
  drawing='<path d="M110 90h380v210H110zM110 90l55 40v170m325-210-55 40v170M110 300h380" fill="none" stroke="currentColor"/><path d="M300 95l-65 195h130z" fill="currentColor" opacity=".09"/><circle cx="300" cy="200" r="18" fill="none" stroke="currentColor"/><path d="M276 270v-25q24-25 48 0v25M210 315h180l20 25H190z" fill="none" stroke="currentColor"/>'
 elif kind=='cards':
  drawing='<path d="M120 100h360v190H120zM120 145h360m-240-45v190m120-190v190" fill="none" stroke="currentColor"/>'
  for x in [145,265,385]:
   drawing+=f'<rect x="{x}" y="165" width="70" height="90" rx="3" fill="currentColor" fill-opacity=".06" stroke="currentColor"/><circle cx="{x+35}" cy="195" r="12" fill="none" stroke="currentColor"/><path d="M{x+15} 235q20-35 40 0" fill="none" stroke="currentColor"/>'
 else:
  drawing='<path d="M130 235h340m-310 0v70m280-70v70M170 135h90v75h-90zM280 155h70v55h-70zM370 115h60v95h-60z" fill="none" stroke="currentColor"/><path d="M182 155h65m-65 15h50m-50 15h60M290 175h45m-45 15h35M382 138h35m-35 15h30" stroke="currentColor"/>'
 svg=f'<svg viewBox="0 0 600 380" aria-hidden="true"><path d="M65 60v260h470V60" fill="none" stroke="currentColor" opacity=".15"/>{drawing}</svg>'
 return f'<figure class="scene {"wide" if wide else ""}" data-scene="{key}"><div class="scene-canvas"><span class="scene-number">Scene {n} / Theater production</span>{svg}<span class="scene-status">Illustration placeholder · {key}</span></div><figcaption><strong>{html.escape(title)}</strong>{html.escape(caption)}</figcaption></figure>'
files=[
('overview','2026-11-27-harness-build-overview-draft.md','episode-booking'),
('made-once','2026-11-27-harness-build-made-once-draft.md',None),
('machinery','2026-11-27-harness-build-built-once-draft.md','technical-rehearsal'),
('every-episode','2026-11-27-harness-build-every-episode-draft.md',None),
('diagram','2026-11-29-harness-build-diagram-draft.md',None)]
def after_opening_paragraph(text, heading, key):
 start=text.index(heading)+len(heading)
 paragraph=text.index('\n\n',start)+2
 end=text.find('\n\n',paragraph)
 if end<0: raise ValueError('Expected opening paragraph after '+heading)
 return text[:end]+'\n\n'+figure(key)+text[end:]
for slug,name,first in files:
 s=(args.exports/name).read_text().split('---',2)[2].strip()
 if first:
  pos=s.find('\n\n',s.find('\n')+1)
  s=s[:pos]+'\n\n'+figure(first)+'\n\n'+s[pos:]
 if slug=='made-once':
  s=after_opening_paragraph(s,'## Casting','casting-booking')
 if slug=='every-episode':
  s=after_opening_paragraph(s,'## Research and dossiers','dramaturg-research')
  s=after_opening_paragraph(s,'## The green room and the script','green-room')
  s=s.replace('Then the script.','### Writing the script\n\n'+figure('table-read')+'\n\nThen the script.',1)
  s=s.replace('At the script pause I read','### Review and revision\n\n'+figure('directors-notes')+'\n\nAt the script pause I read',1)
  s=after_opening_paragraph(s,'## Season memory','memory-archive')
  s=after_opening_paragraph(s,'## Publishing','performance-release')
 if slug=='overview':
  cards='<nav class="project-index" aria-label="Explore this project">'
  for i,(path,title) in enumerate([('made-once','Podcast cast, voices and visual identity'),('machinery','Building a podcast production pipeline'),('every-episode','Producing an AI roundtable episode'),('diagram','The podcast’s cloud production workflow')],1):
   cards+=f'<a href="/work/the-horse-and-the-harness/{path}/">{title} →</a>'
  s=s.replace('## One episode, start to finish',cards+'</nav>\n\n## One episode, start to finish',1)
  s=s.replace('## One episode, start to finish',diagram('episode-overview')+'\n\n## One episode, start to finish',1)
 if slug=='made-once':
  s=s.replace('### The cards',diagram('casting-context')+'\n\n### The cards',1)
 if slug=='every-episode':
  # Replace only the memory ASCII flow; preserve every quoted evidence exhibit.
  s,count=re.subn(r'```\n\s*┌.*?```',lambda _: diagram('memory-loop'),s,count=1,flags=re.S)
  if count != 1:
   raise ValueError('Expected the memory ASCII flow in every-episode')
 # Exhibit labels remain visible; long quoted artifacts become readable body text in the layout.
 (dest/(slug+'.md')).write_text(s+'\n')
print('Prepared five private draft pages in .drafts/.')
