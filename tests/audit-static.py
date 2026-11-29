from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from collections import Counter
import json, re, xml.etree.ElementTree as ET

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]; self.title=''; self.in_title=False; self.ids=set()
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); self.tags.append((tag,a))
        if tag=='title': self.in_title=True
        if a.get('id'): self.ids.add(a['id'])
    def handle_endtag(self, tag):
        if tag=='title': self.in_title=False
    def handle_data(self, data):
        if self.in_title: self.title+=data

pages={}
for path in Path('.').glob('*.html'):
    p=Page(); p.feed(path.read_text()); pages[path.name]=p
titles=[]; descriptions=[]
for name,p in pages.items():
    titles.append(p.title); assert p.title,name
    desc=[a.get('content') for t,a in p.tags if t=='meta' and a.get('name')=='description']
    assert len(desc)==1 and desc[0],name
    descriptions+=desc
    assert sum('btn-primary' in a.get('class','').split() for t,a in p.tags if t in ['a','button'])==1,(name,'primary action')
    assert any('wa-float' in a.get('class','').split() for t,a in p.tags if t=='a'),name
    text=Path(name).read_text()
    assert 'googlesyndication.com/pagead/' not in text,name
    assert 'privacidad-preferencias.js?v=auditoria-20261129' in text,name
    for tag,a in p.tags:
        if tag=='img':
            assert 'alt' in a,(name,'missing alt')
            assert urlsplit(a['src']).path.endswith('.webp'),(name,a['src'])
            assert Path(a['src'].lstrip('/')).stat().st_size<200000,(name,a['src'])
        for key in ['href','src','poster']:
            value=a.get(key,''); u=urlsplit(value)
            if not value or u.scheme or u.netloc: continue
            dest=unquote(u.path).lstrip('/') or ('index.html' if u.path=='/' else name)
            assert Path(dest).exists(),(name,value)
            if u.fragment and dest in pages: assert u.fragment in pages[dest].ids,(name,value)
    if name!='404.html':
        canonical=[a.get('href') for t,a in p.tags if t=='link' and a.get('rel')=='canonical']
        assert canonical==['https://inversioneshernandezrd.com/'+('' if name=='index.html' else name)],(name,canonical)
assert max(Counter(titles).values())==1
assert max(Counter(descriptions).values())==1
locs=[e.text for e in ET.parse('sitemap.xml').iter() if e.tag.endswith('}loc')]
assert len(locs)==28 and len(set(locs))==28
assert 'https://inversioneshernandezrd.com/404.html' not in locs
assert all('https://inversioneshernandezrd.com/'+('' if n=='index.html' else n) in locs for n in pages if n!='404.html')
print('PASS: 29 unique titles/descriptions; 28 canonical sitemap URLs; all local assets/anchors; WebP content images below 200 KB; alt attributes; WhatsApp and one primary action on each page; no automatic ad script')
