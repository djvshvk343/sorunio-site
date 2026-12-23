from pathlib import Path
import json, shutil, re, hashlib
from html import escape
out=Path('_site')
out.mkdir(exist_ok=True)
legacy=Path("photossd-support")
if legacy.is_dir():
    shutil.copytree(legacy,out,dirs_exist_ok=True,ignore=shutil.ignore_patterns(".git","README.md"))
    for f in out.rglob("*"):
        if f.suffix in (".html",".txt",".xml"):
            f.write_text(re.sub(r"[\w.+-]+@(?:gmail\.com|sorunio\.com)", "support@sorunio.com", f.read_text(), flags=re.I).replace("https://djvshvk343.github.io/photossd-support/","https://www.sorunio.com/").replace("/photossd-support/","/"))
    for locale in ("ja","en"):
        for f in (out/locale).rglob("*.html"):
            dest="/"+str(f.relative_to(out/locale))
            f.write_text(f'<!doctype html><html lang="en"><meta charset="utf-8"><title>SORUNIO</title><meta http-equiv="refresh" content="0;url={dest}"><a href="{dest}">Continue to SORUNIO</a></html>')
# Keep inherited Mac-library guides accurate for the expanded 1.3 workflow.
for f in (out/'guides').rglob('*.html'):
    text=f.read_text().replace('Reviewed 29 October 2026', 'Reviewed 17 December 2026').replace('"dateModified": "2026-10-29"', '"dateModified": "2026-12-17"')
    text=text.replace('PhotoSSD’s published workflow is for the Mac library package.', 'This guide covers Mac library viewing. PhotoSSD 1.3 also backs up device photos and browses normal SSD folders; see the <a href="/photossd/#how">current setup instructions</a>.')
    text=text.replace('Open PhotoSSD and use the library selection control.', 'Open PhotoSSD, grant access to the SSD, and choose View Photos and Videos.')
    text=text.replace('features, screenshots and current App Store listing', 'features, setup instructions and current App Store listing')
    f.write_text(text)
(out/"studio").mkdir(exist_ok=True)
if Path("assets").is_dir():
    shutil.copytree("assets",out/"studio",dirs_exist_ok=True)
else:
    for ext in ("webp","svg","css","js","jpg","png"):
        for f in Path(".").glob("*."+ext):
            shutil.copy2(f,out/"studio"/f.name)
apps=sorted([a for a in json.load(open('catalog.json')) if a['published']],key=lambda a:a['order'])
base='https://www.sorunio.com/'
# Apps with their own public inquiry inbox (see the SORUNIO mail ledger).
APP_MAIL={'parkinglive':'parkinglive@sorunio.com'}
css_version=hashlib.sha256((out/'studio/main.css').read_bytes()).hexdigest()[:12]
pages=[]
brand='<a class="brand" href="@index.html"><span>●</span> SORUNIO</a>'
nav='<a href="@index.html#apps">Apps</a><a href="@index.html#about">About</a><a href="@support.html">Support</a><a class="contact" href="@contact.html">Contact <span>↗</span></a>'
def page(path,title,desc,body,a=None):
    pages.append(path)
    url=base+path.replace('index.html','')
    meta={'@context':'https://schema.org','@type':'WebPage','name':title,'url':url,'description':desc,'inLanguage':'en'}
    if a:
        meta.update({'@type':'MobileApplication','name':a['name'],'operatingSystem':'iOS, iPadOS','applicationCategory':a['category']+'Application'})
        if a['store']:meta['downloadUrl']=a['store']
        if a['id']=='photossd':meta.update({'softwareVersion':'1.3','operatingSystem':'iOS 17.0+, iPadOS 17.0+','offers':{'@type':'Offer','price':'0','priceCurrency':'USD'},'featureList':['Back up device photos and videos to SSD','Repeat backups for new or changed items','Browse SSD folders and read-only Mac Photos libraries','Recover eligible deleted items for up to 30 days']})
    html=f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="referrer" content="strict-origin-when-cross-origin"><meta name="google-site-verification" content="eNs2dbOOphXWMgevdtfa7IP_ntMHbtro7x7PGZ-wGJ4"><title>{title} | SORUNIO</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{url}"><meta property="og:title" content="{title} | SORUNIO"><meta property="og:description" content="{escape(desc)}"><meta property="og:type" content="website"><meta property="og:url" content="{url}"><meta property="og:image" content="{base}studio/{'photossd.webp' if a and a['id']=='photossd' else (a['id'] if a else 'studio')+'.jpg'}"><meta name="twitter:card" content="summary_large_image"><link rel="icon" href="@studio/dot.svg"><link rel="stylesheet" href="@studio/main.css?v={css_version}"><script type="application/ld+json">{json.dumps(meta)}</script><script defer src="@studio/ui.js"></script></head>
<body data-app="{a['id'] if a else 'studio'}"><a class="skip" href="#main">Skip to content</a><header>{brand}<button aria-expanded="false" aria-controls="menu">Menu</button><nav id="menu">{nav}</nav></header><main id="main">{body}</main>
<footer>{brand}<nav>{nav}<a href="@privacy.html">Privacy Policy</a><a href="@terms.html">Terms of Use</a></nav><small>Copyright © 2026 SORUNIO</small></footer></body></html>"""
    # Use app-specific support and privacy links throughout product navigation.
    section = path.partition('/')[0]
    if section in {app['id'] for app in apps}:
        for kind in ('support', 'privacy'):
            html = html.replace(f'href="@{kind}.html"', f'href="@{section}/{kind}/"')
    target=out/path
    target.parent.mkdir(exist_ok=True,parents=True)
    target.write_text(html.replace('="@','="'+'../'*path.count('/')))
def img(k,alt='',cls=''):
    ext='png' if Path(k+'.png').exists() and not Path(k+'.webp').exists() else 'webp'
    return f'<img class="{cls}" src="@studio/{k}.{ext}" alt="{alt}" loading="lazy">'
def campaign(a,detail=False):
    k=a['id']; name=a['name']; tag='h1' if detail else 'h2'
    phone=img(a['screens'][0],name+' on iPhone','phone') if a['screens'] else ''
    if a['art']=='drive':
        art='<img class="photo-flow" src="@studio/photossd-flow.svg" alt="Workflow illustration: back up originals from iPhone or iPad to SSD, then browse backups, folders and read-only Mac libraries; not an app screenshot">'
    elif a['art']=='fun':
        art=phone+img('boss','The boss','boss')+img('laugh','A laughing character','laugh')
    elif a['art']=='parking':
        art='<img class="parking-map" src="@studio/parking-map.svg" alt="Illustrated Tokyo street map with parking pins and restriction lines; not an app screenshot">'+img(a['icon'],'Parking Live app icon','parking-icon')
    else:art=img(a['art'],name,'custom')
    action='' if detail else f'<a class="cta" href="@{k}/">Discover {name} <span>↗</span></a>'
    store=f'<a class="store" data-event="store" data-id="{k}" href="{a["store"]}"><img referrerpolicy="no-referrer" loading="lazy" src="https://tools.applemediaservices.com/api/badges/download-on-the-app-store/black/en-us?size=250x83" alt="Download on the App Store"></a>'
    if not a['store']:store='<span class="store store-pending">Coming soon to the App Store</span>'
    headline=a['headline'].replace('|','<br>')
    return f"""<section style="--paper:{a['color']}" class="campaign {a['art']}"><div><div class="identity">{img(a['icon'])}<div>{name}<small>{a['category']}</small></div></div><{tag}>{headline}</{tag}><p>{a['copy']}</p><div class="actions">{action}{store}</div></div><div class="art">{art}</div></section>"""
hero="""<section class="hero"><div><small><i></i>Independent Digital Studio</small><h1>CREATE.<br><em>EXPLORE.</em></h1><p>PhotoSSD, MUKARIO and Parking Live.<br>Ideas that make everyday life better.</p><a class="cta" href="#apps">Explore Our Apps <span>↓</span></a></div>{art}</section>"""
hero=hero.replace('{art}','<div class="hero-art"><span class="disc"></span><span class="burst"></span><span class="star" aria-hidden="true">✳</span>'+''.join(f'<a class="tile" style="--paper:{a["color"]}" href="@{a["id"]}/index.html">{img(a["icon"])}<b>{a["name"]}</b></a>' for a in apps[:3])+'</div>')
band='<div id="apps"><b>Our apps</b><span>✳</span> '+ ' <span>✳</span> '.join(f'<a href="@{a["id"]}/">{a["name"]} ↗</a>' for a in apps)+'</div>'
about="""<section id="about"><small>About us</small><h2>Imagination meets<br>technology<span>.</span></h2><p>We create digital experiences that bring fresh ideas, creativity, and enjoyment to everyday life.</p><a class="cta" href="@contact.html">Contact us ↗</a></section>"""
page('index.html','Create. Explore.','Independent digital studio. Discover PhotoSSD, MUKARIO and Parking Live for iPhone and iPad.',hero+band+''.join(map(campaign,apps))+about)
icons={'YouTube':'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2C0 8.1 0 12 0 12s0 3.9.5 5.8a3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1c.5-1.9.5-5.8.5-5.8s0-3.9-.5-5.8ZM9.6 15.6V8.4L15.8 12z"/></svg>','Instagram':'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="6"/><circle cx="12" cy="12" r="5"/><circle cx="18" cy="6" r=".5"/></svg>','X':'<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M18.244 2.25h3.308l-7.227 8.26 8.502 11.24H16.17l-5.214-6.817L4.99 21.75H1.68l7.73-8.835L1.254 2.25H8.08l4.713 6.231zm-1.161 17.52h1.833L7.084 4.126H5.117z"/></svg>'}
icons['TikTok']='<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.6 1h-3.7v15.1a3.2 3.2 0 1 1-2.8-3.2V9.1a7 7 0 1 0 6.5 7V8.4a9 9 0 0 0 5.4 1.8V6.5A5.4 5.4 0 0 1 16.6 1Z"/></svg>'
def social_buttons(a):
    social=''.join(f'<a class="contact" data-event="social" href="{v}" rel="noopener noreferrer">{icons.get(n,"")}{n} ↗</a>' for n,v in a['social'].items())
    if social:social="<h2>Let's stay connected.</h2><p>Follow us for fresh ideas, new apps and more.</p>"+social
    return social

for a in apps:
    name=a['name']; k=a['id']
    if k == 'photossd':
        page(k+'/index.html',name,a['copy'],campaign(a,True)+Path('photossd-content.html').read_text()+'<section class="details photo-details">'+social_buttons(a)+'</section>',a)
        continue
    steps=''.join(f'<li>{x}</li>' for x in a['points'])
    if k == 'mukario':
        screens = ('<img src="@studio/mukario-rooftop.jpg" alt="MUKARIO on iPhone: Fizz laughing on the rooftop" loading="lazy">'
                   '<img src="@studio/mukario-gym.jpg" alt="MUKARIO on iPad: Sunny in the gym" loading="lazy">')
    elif k == 'parkinglive':
        screens='<img src="@studio/parking-map.svg" alt="Concept illustration of parking pins and restriction lines; not an app screenshot" loading="lazy">'
    else:
        screens=''.join(img(x,name+' on '+device) for x,device in zip(a['screens'],['iPhone','iPad']))
    gallery_heading = '<h2>Plan your next stop.</h2><p>Concept illustration. App screenshots are coming soon.</p>' if k == 'parkinglive' else '<h2>See it in action.</h2>'
    social=social_buttons(a)
    clips=''.join(f'<a class="clip" data-event="play_link" rel="noreferrer" href="{v["url"]}"><span>▶</span><strong>{escape(v["title"])}</strong> Watch on Instagram ↗</a>' for v in a['videos'])
    if clips:clips='<h2>Watch the reels.</h2>'+clips
    mailk=APP_MAIL.get(k,'support@sorunio.com')
    gallery=gallery_heading+'<div class="gallery">'+screens+'</div>' if screens else '<h2>How it works.</h2>'
    page(k+'/index.html',name,a['copy'],campaign(a,True)+f'<section class="details"><small>{name} / iPhone &amp; iPad</small>{gallery}<ol>{steps}</ol>{clips}<a class="cta" href="@{k}/support/">{name} Support ↗</a><p><a href="@{k}/privacy/">Privacy Policy</a> · <a href="mailto:{mailk}">Contact support</a></p>{social}</section>',a)
def info(path,title,body):
    page(path,title,title+' for SORUNIO apps and services.',f'<div class="prose">{body}</div>')
help=Path('photossd-support-content.html').read_text()
info('photossd/support.html','PhotoSSD Support',help)
info('support.html','Support','<h1>App support</h1>'+''.join(f'<p><a href="@{a["id"]}/support/">{a["name"]} Support ↗</a></p>' for a in apps)+'<p><a href="@contact.html">Contact us</a></p>')
info('mukario/support.html','MUKARIO Support',Path('game-support.html').read_text())
info('privacy.html','Privacy Policy',Path('photo-policy.html').read_text().replace('<article class="prose">','<article><a href="@mukario/privacy/">MUKARIO Privacy Policy ↗</a>'))
game,policy=Path('game-support.html').read_text().split('<h2 id="privacy">Privacy Policy</h2>')
for slug,label,guide,notice in [
    ('mukario','MUKARIO',game,'<h1>MUKARIO Privacy Policy</h1>'+policy),
    ('photossd','PhotoSSD',help,Path('photo-policy.html').read_text().replace('href="support.html"','href="@photossd/support/"')),
    ('parkinglive','Parking Live',Path('parking-support.html').read_text(),Path('parking-policy.html').read_text())
]:
    mail=APP_MAIL.get(slug,'support@sorunio.com')
    home=f'<p><a href="@{slug}/">{label}</a> · <a href="mailto:{mail}">Email support</a></p>'
    info(slug+'/support/index.html',label+' Support',guide+f'<p><a href="@{slug}/privacy/">Privacy Policy</a></p>'+home)
    info(slug+'/privacy/index.html',label+' Privacy Policy',notice+home)
info('terms.html' ,'Terms of Use','<h1>Terms of Use</h1><p>Use this site to explore our apps and get support. Please ask before reusing our artwork or brand assets.</p><p>Check each App Store listing for availability, compatibility and applicable license terms. External services have their own terms.</p><a href="@contact.html">Questions? Contact us.</a>')
info('contact.html','Contact','<h1>Say hello.</h1><p>For app support, tell us which app you use, your device model, system version and what happened. Please leave out passwords and private photos.</p><a href="mailto:support@sorunio.com">support@sorunio.com ↗</a>')
info('404.html','Page not found','<h1>Page not found.</h1><a href="/index.html">Back to SORUNIO →</a>')
(out/'404.html').write_text((out/'404.html').read_text().replace('href="','href="/').replace('href="/https','href="https').replace('href="//index','href="/index').replace('href="/#main','href="#main').replace('src="studio','src="/studio'))
sitemap=out/'sitemap.xml'
xml=sitemap.read_text() if sitemap.exists() else '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"></urlset>'
for p in pages[:-1]:
    loc=base+p.replace('index.html','')
    if '<loc>'+loc+'</loc>' not in xml:xml=xml.replace('</urlset>','<url><loc>'+loc+'</loc></url></urlset>')
sitemap.write_text(xml)
