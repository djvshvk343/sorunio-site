from pathlib import Path
import re,json,base64,mimetypes
from urllib.parse import urlsplit,unquote
root=Path('_site')
files=[p for p in root.rglob('*.html') if p.relative_to(root).as_posix() in ['index.html','support.html','privacy.html','terms.html','contact.html','404.html','photossd/index.html','mukario/index.html','photossd/support.html','mukario/support.html']]
for app in json.loads(Path("catalog.json").read_text()):
 if not app["published"]:continue
 slug=app["id"]
 home=(root/slug/"index.html").read_text()
 assert app["store"] in home
 for kind in ("support","privacy"):
  route=f"{slug}/{kind}/"
  assert route in home
  dest=root/route/"index.html"
  assert f'rel="canonical" href="https://www.sorunio.com/{route}"' in dest.read_text()
  files.append(dest)
assert len(files)>=14
for p in files:
 s=p.read_text()
 assert not re.search('[ぁ-ヿ一-鿿]',s),p
 assert '<html lang="en">' in s and '<h1>' in s and 'og:image' in s,p
 json.loads(s.split('application/ld+json">')[1].split('</script>')[0])
 for link in re.findall('(?:href|src)="([^"]+)"',s):
  if link.startswith(('https:', 'mailto:','#')):continue
  target=unquote(urlsplit(link).path)
  file=(root/target[1:] if target.startswith('/') else p.parent/target)
  if file.is_dir():file=file/"index.html"
  assert file.is_file(),(p,file)
 print(p,len(s))
print('Site payload',sum(p.stat().st_size for p in (root/'studio').iterdir()))

for p in root.rglob('*.html'):
    assert not re.search('[ぁ-ヿ一-鿿]',p.read_text()),p
    allowed={"support@sorunio.com"}|({"parkinglive@sorunio.com"} if p.relative_to(root).parts[0]=="parkinglive" else set())
    assert set(re.findall(r"[\w.+-]+@[\w.-]+\.[a-z]+",p.read_text(),re.I)) <= allowed,p
