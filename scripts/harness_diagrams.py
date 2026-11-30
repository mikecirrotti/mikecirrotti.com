"""Responsive SVG excerpts adapted from Cast-Led Episode Pipeline figures 1, 2 and 4."""
import html

def node(x,y,w,title,detail,kind,decision=''):
    title,detail,kind,decision=map(html.escape,[title,detail,kind,decision])
    return f'<g class="process-node"><rect x="{x}" y="{y}" width="{w}" height="100" rx="6"/><text class="process-kind" x="{x+12}" y="{y+18}">{kind}</text><text class="process-title" x="{x+12}" y="{y+42}">{title}</text><text class="process-detail" x="{x+12}" y="{y+62}">{detail}</text>'+ (f'<path class="decision-mark" d="M{x+16} {y+75}l5 5-5 5-5-5z"/><text class="process-decision" x="{x+27}" y="{y+84}">{decision}</text>' if decision else '')+'</g>'

def arrow(points,marker,back=False):
    return f'<path class="process-arrow {"return-arrow" if back else ""}" d="{points}" marker-end="url(#{marker})"/>'

def svg(key,mobile=False):
    marker='arrow-'+key+('-mobile' if mobile else '-wide')
    shapes=''
    if key=='episode-overview':
        labels=[
        ('1 · Research','Questions → dossiers','MODEL + CODE','Spend / dossiers'),
        ('2 · Green room','Briefs → follow-ups','MODEL + CODE','Follow-up review'),
        ('3 · Script','Cue → response','MODEL + CODE','Script + fact sheet'),
        ('4 · Sound','Voices → checked mix','MODEL + CODE','Approve MP3'),
        ('5 · Picture','Frames + captions','CODE','Approve picture'),
        ('6 · Release','Private → public','CODE + MY DECISION','Make public')]
        if mobile:
            width,height=280,790
            positions=[(18,12+i*130) for i in range(6)]
            for i in range(5):shapes+=arrow(f'M140 {112+i*130}V{140+i*130}',marker)
            w=244
        else:
            width,height=630,270
            positions=[(5,8),(220,8),(435,8),(435,160),(220,160),(5,160)]
            for a,b in [(0,1),(1,2),(3,4),(4,5)]:
                x,y=positions[a];xx,yy=positions[b]
                shapes+=arrow(f'M{x+(190 if xx>x else 0)} {y+50}H{xx if xx>x else xx+190}',marker)
            shapes+=arrow('M530 108V158',marker)
            w=190
        for (x,y),label in zip(positions,labels):shapes+=node(x,y,w,*label)
        desc='Six stages: research, green room, script, sound, picture and release. Model work and code checks precede my research, script and media decisions. Sound is approved before picture; upload is private before I make it public.'
    elif key=='casting-context':
        labels=[('Character card','Role and research lane','EDITED BY ME'),('Earlier memory','Prior episodes only','CODE + MODEL'),('Selected model','The actor for this seat','BOOKING CONFIG')]
        if mobile:
            width,height=280,590;w=226
            for i,label in enumerate(labels):
                y=12+i*120;shapes+=node(38,y,w,*label)
                shapes+=arrow(f'M38 {y+50}H18V422H36',marker)
            shapes+=node(38,372,w,'Sarah · booked seat','Topic + these inputs','RESEARCH / MEMO / LINE')
            shapes+='<text class="process-note" x="38" y="505">Card and memory supply context.</text><text class="process-note" x="38" y="528">The selected model writes.</text><text class="process-note" x="38" y="551">A new booking reuses the character.</text>'
        else:
            width,height=630,315
            for x,label in zip([5,220,435],labels):
                shapes+=node(x,8,190,*label)
                shapes+=arrow(f'M{x+95} 108V145H315V175',marker)
            shapes+=node(185,177,260,'Sarah · booked seat','Topic + these inputs','RESEARCH / MEMO / LINE')
            shapes+='<text class="process-note" x="315" y="305" text-anchor="middle">Card and memory supply context; the selected model writes.</text>'
        desc='Sarah’s manually maintained character card, prior episode memory and selected model come together at booking, with the topic. Her model writes her request, position memo and dialogue. Changing the model does not rewrite her character card.'
    else:
        labels=[('Ledger','Words said aloud','COPIED BY CODE'),('Relationships','Exchanges with colleagues','RECORDED BY CODE'),('Reflection','What changed; next time','WRITTEN BY HER MODEL')]
        if mobile:
            width,height=280,690
            for i,label in enumerate(labels):
                y=12+i*120;shapes+=node(38,y,226,*label)
                shapes+=arrow(f'M38 {y+50}H18V422H36',marker)
            shapes+=node(38,372,226,'Working memory','Rebuilt before booking','CODE: CHECK AIR ORDER')
            shapes+=arrow('M151 472V500',marker)
            shapes+=node(38,502,226,'Next episode','Request · memo · lines','CARD REMAINS SEPARATE')
            shapes+=arrow('M151 602V630H4V62H16',marker,True)
            shapes+='<text class="process-note" x="30" y="664">After the episode, new records return.</text>'
        else:
            width,height=630,470
            for x,label in zip([5,220,435],labels):
                shapes+=node(x,8,190,*label)
                shapes+=arrow(f'M{x+95} 108V145H315V175',marker)
            shapes+=node(185,177,260,'Working memory','Rebuilt before booking','CODE: CHECK AIR ORDER')
            shapes+=arrow('M315 277V315',marker)
            shapes+=node(185,317,260,'Next episode','Request · memo · lines','CARD REMAINS SEPARATE')
            shapes+=arrow('M315 417V441H3V145H93V110',marker,True)
            shapes+='<text class="process-note" x="315" y="463" text-anchor="middle">After the episode, new records feed the next booking.</text>'
        desc='The ledger, relationship notes and model-written reflection feed rebuilt working memory. Code excludes episodes that air later than the booking. Memory informs the next request, memo and lines, then the episode adds new records. The manually edited character card remains separate.'
    title={'episode-overview':'An episode, end to end','casting-context':'What comes together at a booking','memory-loop':'Memory returns to the next booking'}[key]
    suffix='mobile' if mobile else 'wide'
    return f'<svg class="diagram-{suffix}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="{key}-{suffix}-title {key}-{suffix}-desc"><title id="{key}-{suffix}-title">{title}</title><desc id="{key}-{suffix}-desc">{html.escape(desc)}</desc><defs><marker id="{marker}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" class="arrow-tip"/></marker></defs>{shapes}</svg>'

def diagram(key):
    titles={'episode-overview':('An episode, end to end','Figure 1','A simplified S1 E4 production flow. Diamonds mark my decisions; the labels distinguish model work and code. Checks run throughout, including quote checks before dossier approval and file fingerprints before upload.'),
    'casting-context':('What comes together at a booking','Figure 2',"Sarah is the through-line. Her card stays mine; memory grows across episodes; the selected model supplies the response."),
    'memory-loop':('Memory returns to the next booking','Figure 4','Earlier episodes become context for the next booking. The last is retained in full, recent ones summarized and older ones reduced to positions held or changed.')}
    title,source,caption=titles[key]
    return f'<figure class="process-diagram" data-diagram="{key}"><figcaption><span class="diagram-label">Implementation diagram · adapted from {source}</span><strong>{title}</strong></figcaption>{svg(key)}{svg(key,True)}<p class="diagram-caption">{html.escape(caption)}</p><p class="diagram-source">Source: Cast-Led Episode Pipeline, {source.lower()}; redrawn for these S1 E4 pages. Diagram of the process, rather than a recorded run output.</p></figure>'
