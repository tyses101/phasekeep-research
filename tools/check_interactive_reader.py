"""Lightweight publication checks; no scientific simulations. Run from any directory."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json, subprocess, collections
ROOT=Path(__file__).resolve().parents[1]
BASE='795350bf0d1d8cbc3f07d6a16fbd1cc234889b5e'
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__();self.ids=[];self.links=[];self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href'):self.links.append(a['href'])
        if tag in ('img','script') and a.get('src'):self.links.append(a['src'])
cache={}
def parse(path):
    if path not in cache:cache[path]=Page(path.read_text(encoding='utf-8'))
    return cache[path]
errors=[]
pages=[ROOT/'reader.html',ROOT/'research-index.html',ROOT/'index.html']+list((ROOT/'development').rglob('*.html'))
for path in pages:
    p=parse(path)
    for ident,n in collections.Counter(p.ids).items():
        if n>1:errors.append(f'{path.relative_to(ROOT)}: duplicate id {ident}')
    for href in p.links:
        u=urlsplit(href)
        if u.scheme or u.netloc:continue
        target=(path.parent/unquote(u.path)).resolve() if u.path else path
        if target.is_dir():target=target/'index.html'
        if not target.exists():errors.append(f'{path.relative_to(ROOT)}: missing {href}');continue
        if u.fragment and target.suffix=='.html' and unquote(u.fragment) not in parse(target).ids:errors.append(f'{path.relative_to(ROOT)}: missing anchor {href}')
old=subprocess.check_output(['git','show',BASE+':reader.html'],cwd=ROOT).decode('utf-8')
missing=set(Page(old).ids)-set(parse(ROOT/'reader.html').ids)
if missing:errors.append('Removed reader anchors: '+str(sorted(missing)))
frozen=subprocess.check_output(['git','ls-tree','-r','--name-only',BASE,'library','library-edition-04','releases','reader-rev-h.html'],cwd=ROOT).decode().splitlines()
for name in frozen:
    original=subprocess.check_output(['git','show',BASE+':'+name],cwd=ROOT)
    if not (ROOT/name).exists() or (ROOT/name).read_bytes()!=original:errors.append('Frozen bytes changed: '+name)
manifest=json.loads((ROOT/'reader-content-map.json').read_text(encoding='utf-8'))
assert len(manifest['pathway'])==12
assert len(manifest['chapters'])==len(set(c['id'] for c in manifest['chapters']))
for chapter in manifest['chapters']:
    assert chapter['id'] in parse(ROOT/'reader.html').ids
    assert (ROOT/chapter['html']).exists() and (ROOT/chapter['markdown']).exists()
if errors:
    print('\n'.join(errors));raise SystemExit(1)
print(f'PASS: {len(pages)} HTML pages; internal links/anchors; all legacy reader anchors; {len(frozen)} frozen files byte-identical; {len(manifest["chapters"])} mapped chapters; 12 learning levels.')
