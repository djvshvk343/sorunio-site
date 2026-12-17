"""Validate every generated local link and anchor, and PhotoSSD release content."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import json
root=Path('_site').resolve()
class Doc(HTMLParser):
    def __init__(self,text):
        super().__init__(); self.links=[]; self.ids=set(); self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for key in ('href','src'):
            if a.get(key):self.links.append(a[key])
docs={p:Doc(p.read_text()) for p in root.rglob('*.html')}
count=0
for p,doc in docs.items():
    for link in doc.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        dest=(root/u.path.lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)).resolve() if u.path else p
        if dest.is_dir():dest/='index.html'
        assert dest.is_file(),(p,link)
        if u.fragment and dest in docs:assert unquote(u.fragment) in docs[dest].ids,(p,link)
        count+=1
home=(root/'photossd/index.html').read_text()
for marker in ['PhotoSSD 1.3','new or changed','30 days','Wi-Fi','Limited access','Hidden items','no subscription','read-only','not an app screenshot']:
    assert marker in home,marker
assert 'phone.webp' not in home and 'tablet.webp' not in home
assert home.count('<h1>')==1
lookup=json.loads(Path('docs/apple-lookup-us-2026-12-17.json').read_text())['results'][0]
assert lookup['version']=='1.3' and lookup['price']==0 and lookup['minimumOsVersion']=='17.0'
print(f'PASS: {len(docs)} HTML pages, {count} local links/assets/anchors; release evidence and current feature copy')
