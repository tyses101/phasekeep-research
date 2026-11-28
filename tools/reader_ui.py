"""Deterministic reader shell. Source chapters are never modified."""
import html, json, re

EVIDENCE = {
 'ESTABLISHED':'Supported scientific foundations; not a PhaseKeep discovery.',
 'REPORTED':'A source or contributor reports it; read the reproduction scope.',
 'DERIVED':'A mathematical result under stated assumptions.',
 'SIMULATED':'A numerical model result, not hardware validation.',
 'ASSUMED':'An input or modeling choice, not a measurement.',
 'PROPOSED':'An idea or design awaiting a test.',
 'MEASURED':'A hardware measurement. None claimed for PhaseKeep.',
 'UNVERIFIED':'A claim not yet checked to the required standard.',
 'BLOCKED':'Progress requires a missing source, parameter or capability.'}

def render(root, groups, sections, options, legacy_style):
    assets=root/'assets/reader'
    levels=json.loads((assets/'pathway.json').read_text(encoding='utf-8'))
    inventory=[]
    for group,base,items,md_dir,note in groups:
        for filename,title in items:
            slug=filename[:-5]
            inventory.append(dict(id=slug,title=html.unescape(title),group=group,html=f'{base}/{filename}',markdown=f'{md_dir}/{slug}.md',historical=base in ('library','library-edition-04')))
    byid={c['id']:c for c in inventory}
    def link(slug):
        title={'lab-polarization':'Polarization lab','lab-interference':'Interference lab'}.get(slug)
        if title is None: title=byid[slug]['title']
        return f'<a href="#{slug}">{html.escape(title)}</a>'
    pathway=''.join('<li><h2>'+html.escape(l['title'])+'</h2><p>'+html.escape(l['status'])+'</p><div class="actions">'+' · '.join(link(s) for s in l['chapters']+l.get('labs',[]))+'</div></li>' for l in levels)
    catalog=''.join(f'<article class="catalog-entry" data-chapter="{c["id"]}">{link(c["id"])}<p>{html.escape(c["group"])}</p></article>' for c in inventory)
    labs=(assets/'labs.html').read_text(encoding='utf-8') if (assets/'labs.html').exists() else ''
    math=(assets/'lab-math.js').read_text(encoding='utf-8') if (assets/'lab-math.js').exists() else ''
    script=(assets/'reader.js').read_text(encoding='utf-8')
    if (assets/'labs.js').exists(): script+='\n'+(assets/'labs.js').read_text(encoding='utf-8')
    values={'LEGACY_CSS':legacy_style,'CSS':(assets/'reader.css').read_text(encoding='utf-8'),'COUNT':str(len(inventory)), 'PATHWAY':pathway,'CATALOG':catalog,'EVIDENCE':''.join('<dt>'+k+'</dt><dd>'+html.escape(v)+'</dd>' for k,v in EVIDENCE.items()),'EVIDENCE_OPTIONS':''.join('<option>'+k+'</option>' for k in EVIDENCE),'OPTIONS':''.join(options),'SECTIONS':'\n'.join(sections),'LABS':labs,'MATH':math,'JS':script}
    page=(assets/'shell.html').read_text(encoding='utf-8')
    for k,v in values.items():page=page.replace('__'+k+'__',v)
    assert not re.search(r'__[A-Z_]+__',page)
    (root/'reader-content-map.json').write_text(json.dumps({'snapshot':'2026-11-28','chapters':inventory,'pathway':levels,'evidence_labels':EVIDENCE},ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
    return page
