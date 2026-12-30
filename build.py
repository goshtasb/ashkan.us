"""Builds two things from the same text and design:
   docs/     plain static pages, served by GitHub Pages or any web host
   preview/  one self-contained file with every page inside
Run: python3 build.py   (nothing to install)"""
import base64,re,shutil
from pathlib import Path
from content import *
R=Path(__file__).parent
EMAIL='ashkan@ashkan.us'   # where the contact button writes to
css=(R/'style.css').read_text();js=(R/'site.js').read_text();router=(R/'router.js').read_text()
def logo(n):   # the AG logo, redrawn as a vector from the picture on the current site
    return f'<svg viewBox="84 94 425 404" aria-hidden="true"><defs><linearGradient id="ag{n}" gradientUnits="userSpaceOnUse" x1="244.5" y1="106.4" x2="357.6" y2="520.5"><stop stop-color="#feba3f"/><stop offset=".2" stop-color="#fd9c3f"/><stop offset=".4" stop-color="#fe7a3f"/><stop offset=".6" stop-color="#f25633"/><stop offset=".8" stop-color="#e53229"/><stop offset="1" stop-color="#d60f1c"/></linearGradient></defs><path fill="url(#ag{n})" fill-rule="evenodd" d="{AG}"/></svg>'
AG=(R/'logo.path').read_text()
import hashlib
VER=hashlib.sha256((R/'style.css').read_bytes()+(R/'site.js').read_bytes()).hexdigest()[:8]   # makes browsers load new styles right away
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">'
bars=''.join(f'<rect x="{60+i*17}" y="{250-h/2}" width="9" height="{h}" rx="4.5"/>' for i,h in enumerate([30,54,92,140,88,46,70,120,176,214,150,96,58,40,84,132,190,232,168,110,64,38,72,118,160,204,148,90,52,76,124,170,112,66,44,80,108,62,34,20]))
ART={
'orbo':'''<svg viewBox="0 0 800 500" role="img" aria-label="Orbo"><rect width="800" height="500" fill="#22241e"/><rect x="318" y="58" width="164" height="300" rx="28" fill="none" stroke="#ecede5" stroke-width="8"/><rect x="372" y="80" width="56" height="8" rx="4" fill="#8f947f"/><circle cx="400" cy="322" r="11" fill="#ffb73d"/><text x="56" y="452" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="66" letter-spacing="-4" fill="#ecede5">Orbo</text></svg>''',
'xorj':'''<svg viewBox="0 0 800 500" role="img" aria-label="XORJ"><rect width="800" height="500" fill="#22241e"/><rect x="268" y="58" width="264" height="292" rx="28" fill="none" stroke="#ecede5" stroke-width="8"/><circle cx="400" cy="196" r="78" fill="none" stroke="#ffb73d" stroke-width="8"/><circle cx="400" cy="196" r="16" fill="#ffb73d"/><path d="M400 118v28M400 246v28M322 196h28M450 196h28" stroke="#8f947f" stroke-width="6" stroke-linecap="round"/><path d="M168 196H248M552 196h80" stroke="#8f947f" stroke-width="4" stroke-linecap="round"/><circle cx="156" cy="196" r="10" fill="#e7683a"/><circle cx="644" cy="196" r="10" fill="#e7683a"/><text x="56" y="452" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="66" letter-spacing="-4" fill="#ecede5">XORJ</text></svg>''',
'ufyr':'''<svg viewBox="0 0 800 500" role="img" aria-label="UFYR"><rect width="800" height="500" fill="#22241e"/><path d="M214 118h372v236H214z" fill="none" stroke="#8f947f" stroke-width="3" stroke-dasharray="10 8"/><path d="M268 330V168h88v62h88v-62h88v162z" fill="none" stroke="#ecede5" stroke-width="8" stroke-linejoin="round"/><path d="M268 168l132-62 132 62" fill="none" stroke="#ffb73d" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/><rect x="372" y="248" width="56" height="82" fill="none" stroke="#8f947f" stroke-width="6"/><text x="56" y="452" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="66" letter-spacing="-4" fill="#ecede5">UFYR</text></svg>''',
'opencouncil':f'''<svg viewBox="0 0 800 500" role="img" aria-label="Three circles, Claude, Gemini and Grok, overlapping above the verdicts go, no-go and conditional"><rect width="800" height="500" fill="#22241e"/><g fill-opacity=".92" style="mix-blend-mode:normal"><circle cx="265" cy="185" r="135" fill="#ecede5"/><circle cx="400" cy="185" r="135" fill="#ffb73d" fill-opacity=".9"/><circle cx="535" cy="185" r="135" fill="#8f947f" fill-opacity=".85"/></g><g font-family="Inter,Arial,sans-serif" font-weight="600" font-size="34" letter-spacing="-1.4" text-anchor="middle"><g fill="#22241e"><text x="205" y="196">Claude</text><text x="400" y="196">Gemini</text><text x="597" y="196">Grok</text></g><g fill="#ecede5"><text x="165" y="425">go</text><text x="340" y="425">no-go</text><text x="585" y="425">conditional</text></g></g><path d="M130 372H670" stroke="#8f947f" stroke-width="2"/></svg>''',
'nars-jarvis':'''<svg viewBox="0 0 800 500" role="img" aria-label="Two linked circles: a language model that talks and a reasoner that remembers"><rect width="800" height="500" fill="#e7683a"/><circle cx="285" cy="205" r="140" fill="#ecede5"/><path d="M215 175H345M215 207H355M215 239H305" stroke="#22241e" stroke-width="7" stroke-linecap="round"/><circle cx="515" cy="205" r="140" fill="none" stroke="#22241e" stroke-width="3"/><g fill="#22241e"><circle cx="515" cy="205" r="9"/><circle cx="455" cy="150" r="7"/><circle cx="580" cy="160" r="7"/><circle cx="565" cy="270" r="7"/><circle cx="470" cy="275" r="7"/></g><path d="M515 205L455 150M515 205L580 160M515 205L565 270M515 205L470 275M455 150L580 160M470 275L565 270" fill="none" stroke="#22241e" stroke-width="2.4"/><g font-family="Inter,Arial,sans-serif" font-weight="600" font-size="34" letter-spacing="-1.4" text-anchor="middle" fill="#22241e"><text x="285" y="425">talks</text><text x="515" y="425">remembers</text></g></svg>''',
'musickong':f'''<svg viewBox="0 0 800 500" role="img" aria-label="MusicKong"><rect width="800" height="500" fill="#cfe0f4"/><g fill="#f08a1c">{bars}</g><text x="56" y="452" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="66" letter-spacing="-4" fill="#173a6b">MusicKong</text></svg>''',
}
COURT='''<svg class="court" viewBox="0 0 330 200" role="img" aria-label="A tennis court from above with a ball in play"><rect width="330" height="200" fill="#2f5fa8"/><g fill="none" stroke="#f7f8ee" stroke-width="1.8"><path d="M34 30v140h262V30zM34 47h262M34 153h262M104 47v106M226 47v106M104 100h122M34 100h6M296 100h-6"/></g><path d="M165 18v164" stroke="#22241e" stroke-width="2.4"/><path d="M46 138Q150 108 248 66" fill="none" stroke="#e2ff24" stroke-width="1.8" stroke-dasharray="1 7" stroke-linecap="round"/><circle cx="250" cy="65" r="6.5" fill="#e2ff24"/></svg>'''
SEO={'home':'Ashkan Goshtasb','about':'About Me | Ashkan Goshtasb','blog':'Blog | Ashkan Goshtasb','contact-me':'Contact Me | Ashkan Goshtasb'}

def art(i,attr=''):
    return ART.get(i) or f'<img src="{{{{img:{i}.jpg}}}}" alt="{({"omniglass":"The OmniGlass logo, a glowing blue hexagon around a command prompt","eagle-eye":"The Project Eagle Eye demo, with simulated people on a floor plan"}|dict(vooj="VOOJ logo in gold on black",anie="The ANIE home page",biditbot="The BidItBot home page"))[i]}" width="1200" height="750"{attr}>'
def project(p,preview):
    links='';i=p['id']
    if p.get('story'): links+=f'<a class="go" href="[[{i}]]">Read the story</a>'
    if 'video' in p:
        emb,url,t=p['video'];label=f'<span class="play">Watch the video</span>'
        panel=(f'<a class="panel" href="{url}" aria-label="Watch the {t}">{art(i)}{label}</a>' if preview else
               f'<button class="panel" type="button" data-video="{emb}" data-title="{t}" aria-label="Play the {t}">{art(i)}{label}</button>')
        links+=f'<a class="plain" href="{url}">Watch on {"Vimeo" if "vimeo" in url else "YouTube"}</a>'
    elif p.get('story'):
        panel=f'<a class="panel" href="[[{i}]]" aria-label="Read the story of {p["name"]}">{art(i)}</a>'
    else:
        t,u=p['links'][0];panel=f'<a class="panel" href="{u}" aria-label="{p["name"]+" on GitHub" if "github.com" in u else "Visit "+p["name"]}">{art(i)}</a>'
    for t,u in p.get('links',[]): links+=f'<a class="plain" href="{u}">{t}</a>'
    return f'<details name="projects"><summary><b>{p["name"]}</b><span class="label">{p["kind"]}</span></summary><div class="open">{panel}<div><p>{p["text"]}</p><div class="links">{links}</div></div></div></details>'
rows=lambda:''.join(f'<a class="row" href="[[{p["id"]}]]"><span class="label">{p["date"]}</span><h3>{p["title"]}</h3><p>{p["deck"]}</p></a>' for p in POSTS)
def contact(preview,h1=False,n=''):
    head='' if h1 else '<h2 class="label">Contact</h2>'
    q='<p class="ask">Questions or comments?</p>'
    return f'''<div class="contact"><div>{head}{q}<p>Send me a message or ask me a question. I will do my best to get back to you soon!</p><p class="label">Santa Monica, California</p></div>
<div class="write"><a class="address" href="mailto:{EMAIL}">{EMAIL}</a><a class="button" href="mailto:{EMAIL}">Email me</a></div></div>'''

def pages(preview):
    out={}
    out['home']=f'''<section class="hero"><p class="lead">taking full credit,</p><h1 class="name">Ashkan Goshtasb</h1>
<div class="cols"><p class="tag">Entrepreneur, technologist, digital product consultant &amp; self&#8209;designated <mark>adult in charge</mark>.</p>
<div class="intro"><p>I enjoy finding solutions to everyday problems, and I like building software, mostly to cure my own headaches. If it happens to cure yours too, you’re welcome.</p><a class="go" href="[[#projects]]">See what I’ve built</a></div>
<span class="side">Deep down the AI and robotics rabbit hole.</span></div></section>
<section class="band" id="projects"><div class="bandhead"><h2 class="big">Cures for my own headaches</h2><span class="label">Pick one to look inside</span></div>{''.join(project(p,preview) for p in PROJECTS)}<div class="foot2 label"><span>If they happen to cure yours too,</span><span>you’re welcome.</span></div></section>
<section class="band" id="writing"><div class="bandhead"><h2 class="label">Writing</h2><span class="label">How they started, and how one of them lost.</span></div>{rows()}</section>
<section class="band" id="contact">{contact(preview)}</section>'''
    out['about']=f'''<section class="page"><p class="label">The adult in charge</p><h1>About Me</h1><p class="deck">I build software, mostly to cure my own <mark>headaches</mark>. Then I go and hit tennis balls.</p>
<p class="label" style="margin-bottom:34px">Santa Monica, California</p>{''.join(f'<div class="split"><h2>{h}</h2><div class="body"><p>{t}</p>{COURT if h=="Hobbies" else ""}</div></div>' for h,t in ABOUT)}</section>
<a class="next" href="[[contact-me]]"><span class="label">Want to rally?</span><strong>Get in touch</strong></a>'''
    out['blog']=f'<section class="page"><h1>Blog</h1><div style="margin-bottom:clamp(60px,8vw,120px)">{rows()}</div></section>'
    out['contact-me']=f'<section class="page" style="padding-bottom:clamp(60px,8vw,120px)"><h1>Contact Me</h1>{contact(preview,True,"2")}</section>'
    for k,p in enumerate(POSTS):
        n=POSTS[(k+1)%len(POSTS)];name=next((q['name'] for q in PROJECTS if q['id']==p['id']), p.get('name') or p['id'])
        pic=f'<div class="panel">{art(p["id"])}</div>' if p['id'] in ART or (R/'img'/f'{p["id"]}.jpg').exists() else ''
        sections=''.join((f'<section class="split"><h2>{h}</h2><div class="body">{b}</div></section>' if h else f'<section class="split"><span></span><div class="body">{b}</div></section>') for h,b in p['body'])
        out[p['id']]=f'''<article class="page post"><p class="label crumb"><a href="[[blog]]">Blog</a> / {name}</p><h1>{p["title"]}</h1>{pic}
<div class="top"><span class="label">{"<br>".join(p["by"].split(" · "))}</span><p>{p["deck"]}</p></div>{sections}</article>
<a class="next" href="[[{n["id"]}]]"><span class="label">Read next</span><strong>{n["title"]}</strong></a>'''
    return out
def chrome(main,here=None):
    cur=lambda k:' aria-current="page"' if k==here else ''
    return f'''<a class="skip" href="#main">Skip to content</a><div id="mark">{logo("a")}</div><div class="wrap"><header><a class="brand" href="[[home]]"><span class="dot">{logo("b")}</span>Ashkan Goshtasb</a><button id="menu" aria-expanded="false" aria-controls="nav">Menu</button>
<nav class="main" id="nav" aria-label="Main"><a href="[[#projects]]">Projects</a><a href="[[blog]]"{cur("blog")}>Blog</a><a href="[[about]]"{cur("about")}>About Me</a><a href="[[contact-me]]"{cur("contact-me")}>Contact</a></nav></header>
<main id="main">{main}</main>
<footer><a class="name" href="[[home]]">Ashkan Goshtasb</a><div class="fine label"><span>I’m always looking for an excuse to play.</span><span><a href="{LINKEDIN}">LinkedIn</a><a href="{X}">X</a></span><span>© 2026 Ashkan Goshtasb</span></div></footer></div>'''
ICON="data:image/svg+xml,"+logo("c").replace('<svg ','<svg xmlns=%22http://www.w3.org/2000/svg%22 ').replace('"','%22').replace('#','%23').replace('<','%3C').replace('>','%3E')

# --- plain pages
S=R/'docs';shutil.rmtree(S,ignore_errors=True);(S/'assets').mkdir(parents=True)
for f in (R/'img').glob('*.jpg'): shutil.copy(f,S/'assets')
(S/'assets/style.css').write_text(css);(S/'assets/site.js').write_text(js)
desc={'home':'Ashkan Goshtasb: entrepreneur, technologist, digital product consultant and self-designated adult in charge.','about':'Building software, playing tennis, and going down the AI and robotics rabbit hole.','blog':'Notes from Ashkan Goshtasb on building software and AI tools.','contact-me':'Send Ashkan Goshtasb a message.'}|{p['id']:p['deck'] for p in POSTS}
SEO|={p['id']:p['seo'] for p in POSTS}
for k,main in pages(False).items():
    up='' if k=='home' else '../'
    def link(m):
        t=m[1]
        if t.startswith('#'): return (t if k=='home' else up+t) 
        return (up or './') if t=='home' else f'{up}{t}/'
    h=re.sub(r'\[\[(.+?)\]\]',link,chrome(main,k));h=re.sub(r'\{\{img:(.+?)\}\}',up+r'assets/\1',h)
    url='https://ashkan.us/'+('' if k=='home' else k+'/')
    d=S if k=='home' else S/k;d.mkdir(exist_ok=True)
    (d/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{SEO[k]}</title>
<meta name="description" content="{desc[k]}"><link rel="canonical" href="{url}"><meta property="og:title" content="{SEO[k]}"><meta property="og:description" content="{desc[k]}"><meta property="og:url" content="{url}"><meta name="theme-color" content="#ecede5">
<link rel="icon" href="{ICON}">{FONT}<link rel="stylesheet" href="{up}assets/style.css?v={VER}"></head>
<body>{h}<script src="{up}assets/site.js?v={VER}"></script></body></html>''')
(S/'.nojekyll').touch()
(S/'CNAME').write_text('ashkan.us')
(S/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://ashkan.us/{"" if k=="home" else k+"/"}</loc></url>' for k in SEO)+'</urlset>')

# --- one-file preview
V=R/'preview';V.mkdir(exist_ok=True)
SEO['home']='Ashkan Goshtasb'
main=''.join(f'<div data-view="{k}" data-title="{SEO[k]}"{"" if k=="home" else " hidden"}>{m}</div>' for k,m in pages(True).items())
main=main.replace('id="sent"','class="sent"')
h=re.sub(r'\[\[#?(.+?)\]\]',r'#\1',chrome(main))
h=re.sub(r'\{\{img:(.+?)\}\}',lambda m:'data:image/jpeg;base64,'+base64.b64encode((R/'img'/m[1]).read_bytes()).decode(),h)
hot=(R/'hot.html').read_text() if (R/'hot.html').exists() else ''
(V/'index.html').write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Ashkan Goshtasb website preview</title>
<meta name="claude:search" content="Preview of a personal website: a very large name, a list of projects that open in place, blog posts, an about page and an email button. Pale ground, near-black type and a line-drawn monogram logo that follows the pointer. Also called a portfolio or homepage redesign.">
{FONT}<style>{css.replace('#sent','.sent')}[hidden]{{display:none!important}}</style></head>
<body>{h}<script>{router}</script><script>{js.replace("#sent",".sent")}</script>{hot}</body></html>''')
print({p.relative_to(R).as_posix():p.stat().st_size for p in [*S.rglob('*.html'),V/'index.html']})
