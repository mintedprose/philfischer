"""Builds every page of drphilipfischer.com, following the Site Plan v2 wireframes.

Run from anywhere:  python _tools/build_site.py
Page wording lives in this file (one place); articles come from _tools/articles.json.
Re-run after any change; it rewrites the .html files.
"""
import os, re, json, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, '_tools', 'articles.json'), encoding='utf8'))
ARTS = DATA['articles']                      # newest first
def fix_links(h):
    # links that were already broken on Ghost: missing https://, or pointing at a file on someone's Desktop
    h = re.sub(r'href="((?:www\.)?[\w-]+\.(?:com|io|org|net)[^"]*)"', r'href="https://\1"', h)
    return re.sub(r'<a [^>]*href="file:[^"]*"[^>]*>(.*?)</a>', r'\1', h, flags=re.S)
for _a in ARTS: _a['html'] = fix_links(_a['html'])
# one article carried an old italic bio from Ghost; every article gets the same author box instead
import re as _re
for _a in ARTS:
    # a few Ghost exports carry a stray </div> that pushed the author box out of the article column
    while _a['html'].count('</div>') > len(_re.findall(r'<div[\s>]', _a['html'])):
        _i = _a['html'].rfind('</div>'); _a['html'] = _a['html'][:_i] + _a['html'][_i + 6:]
    _a['html'] = _re.sub(r'(?:<p>(?:&nbsp;|\s)*</p>)?<p><em>Philip J\. Fischer is a finance PhD.*?</p>', '', _a['html'], flags=_re.S)
    _a['html'] = _re.sub(r'<a href="fn#\d+">(\[\d+\])</a>', r'\1', _a['html'])  # dead footnote links from Ghost
    _a['html'] = _re.sub(r'(?:<hr>)?<p>Philip Fischer, a former Wall Street managing director, is the author of.*?</p>', '', _a['html'], flags=_re.S)
CSS_V = '20261230f'
SITE = 'https://drphilipfischer.com/'
BOOK_URL = 'https://tinyurl.com/you-are-ais-best-friend'
MP = 'https://www.mintedprose.com/books/'
BOOK_MAIL = 'mailto:info@ebooleant.com?subject=Speaking%20Inquiry%20for%20Dr.%20Philip%20Fischer'
CONSULT_MAIL = 'mailto:info@ebooleant.com?subject=Consulting%20Inquiry%20for%20Dr.%20Philip%20Fischer'
SIGNUP_LINE = 'All things AI &amp; Quantum'
# Phil's Google Sheet web app (Apps Script inside 'Dr. Philip Fischer – Subscribers')
SIGNUP_URL = 'https://script.google.com/macros/s/AKfycbx-ysro-hn7YaVQu2PzDosGVu6txgHK4fWXU31tWhm3qDcigoK28mnSVT2Co270PrXR2w/exec'
METRICOOL = '<script>function loadScript(a){var b=document.getElementsByTagName("head")[0],c=document.createElement("script");c.type="text/javascript",c.src="https://tracker.metricool.com/resources/be.js",c.onreadystatechange=a,c.onload=a,b.appendChild(c)}loadScript(function(){beTracker.t({hash:"ac4c85703d8fc4afb7a4c603229274e6"})});</script>'
GA_ID = 'G-GETNN9HMZR'  # Google Analytics, Linda's account, property "Dr. Philip Fischer"
GOOGLE_ANALYTICS = f'<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{GA_ID}");</script>'
NAV = [('speaking/', 'Speaking'), ('books/', 'Books'), ('articles/', 'Articles'),
       ('about/', 'About')]
X_HANDLE = 'PJFischerPhD'

SOCIAL = [
  ('LinkedIn','https://www.linkedin.com/in/philipjfischer','<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/>'),
  ('Facebook','https://www.facebook.com/drphilipfischer','<path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.04V9.41c0-3.02 1.8-4.7 4.54-4.7 1.31 0 2.68.24 2.68.24v2.97h-1.5c-1.5 0-1.96.93-1.96 1.89v2.26h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/>'),
  ('X','https://x.com/PJFischerPhD','<path d="M18.9 1.15h3.68l-8.04 9.19L24 22.85h-7.4l-5.8-7.58-6.63 7.58H.48l8.6-9.83L0 1.15h7.59l5.24 6.93 6.07-6.93zm-1.29 19.5h2.04L6.48 3.24H4.3l13.31 17.41z"/>'),
  ('YouTube','https://www.youtube.com/channel/UCXz87T1hJxecJvtcNn7BaHg','<path d="M23.5 6.19a3.02 3.02 0 0 0-2.12-2.14C19.5 3.55 12 3.55 12 3.55s-7.5 0-9.38.5A3.02 3.02 0 0 0 .5 6.19C0 8.07 0 12 0 12s0 3.93.5 5.81a3.02 3.02 0 0 0 2.12 2.14c1.88.5 9.38.5 9.38.5s7.5 0 9.38-.5a3.02 3.02 0 0 0 2.12-2.14C24 15.93 24 12 24 12s0-3.93-.5-5.81zM9.55 15.57V8.43L15.82 12l-6.27 3.57z"/>'),
  ('Instagram','https://www.instagram.com/drphilipfischer/','<path d="M12 2.16c3.2 0 3.58.01 4.85.07 1.17.05 1.8.25 2.23.41.56.22.96.48 1.38.9.42.42.68.82.9 1.38.16.42.36 1.06.41 2.23.06 1.27.07 1.65.07 4.85s-.01 3.58-.07 4.85c-.05 1.17-.25 1.8-.41 2.23-.22.56-.48.96-.9 1.38-.42.42-.82.68-1.38.9-.42.16-1.06.36-2.23.41-1.27.06-1.65.07-4.85.07s-3.58-.01-4.85-.07c-1.17-.05-1.8-.25-2.23-.41a3.7 3.7 0 0 1-1.38-.9 3.7 3.7 0 0 1-.9-1.38c-.16-.42-.36-1.06-.41-2.23C2.17 15.58 2.16 15.2 2.16 12s.01-3.58.07-4.85c.05-1.17.25-1.8.41-2.23.22-.56.48-.96.9-1.38.42-.42.82-.68 1.38-.9.42-.16 1.06-.36 2.23-.41C8.42 2.17 8.8 2.16 12 2.16zM12 0C8.74 0 8.33.01 7.05.07 5.78.13 4.9.33 4.14.63a5.86 5.86 0 0 0-2.13 1.38A5.86 5.86 0 0 0 .63 4.14C.33 4.9.13 5.78.07 7.05.01 8.33 0 8.74 0 12s.01 3.67.07 4.95c.06 1.27.26 2.15.56 2.91.3.79.72 1.46 1.38 2.13a5.86 5.86 0 0 0 2.13 1.38c.76.3 1.64.5 2.91.56C8.33 23.99 8.74 24 12 24s3.67-.01 4.95-.07c1.27-.06 2.15-.26 2.91-.56a5.86 5.86 0 0 0 2.13-1.38 5.86 5.86 0 0 0 1.38-2.13c.3-.76.5-1.64.56-2.91.06-1.28.07-1.69.07-4.95s-.01-3.67-.07-4.95c-.06-1.27-.26-2.15-.56-2.91a5.86 5.86 0 0 0-1.38-2.13A5.86 5.86 0 0 0 19.86.63C19.1.33 18.22.13 16.95.07 15.67.01 15.26 0 12 0zm0 5.84a6.16 6.16 0 1 0 0 12.32 6.16 6.16 0 0 0 0-12.32zM12 16a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.85a1.44 1.44 0 1 0 0 2.88 1.44 1.44 0 0 0 0-2.88z"/>'),
]
def social_icons(cls):
    return '<ul class="social '+cls+'">' + ''.join(
        f'<li><a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false" fill="currentColor">{d}</svg></a></li>'
        for n,u,d in SOCIAL) + '</ul>'
SOCIAL_HEAD = social_icons('social-head')
SOCIAL_FOOT = social_icons('social-foot')
SOCIAL_HERO = social_icons('social-hero')
       # Phil's X account (Linda, Dec 27 2026)
ADVISORS_PAGE = False           # Linda swapped For Advisors for the X feed (Dec 27 2026); True brings the page back
TOPICS = [('ai', 'AI'), ('fed-economy', 'Fed & Economy'), ('crypto', 'Crypto & Digital Money'),
          ('states-munis', 'States & Munis'), ('forbes', 'Forbes Q&A')]
TOPIC_SLUG = {name: slug for slug, name in TOPICS}
esc = lambda s: html.escape(s, quote=False)
def nice_date(d):
    d = datetime.date.fromisoformat(d); return d.strftime('%b ') + str(d.day) + d.strftime(', %Y')


def page(path, title, desc, body, current=None, og_image='assets/hero.jpg'):
    r = '../' * path.count('/')
    url = SITE + (path[:-10] if path.endswith('index.html') else path)
    cur = ' aria-current="page"'
    nav = '\n'.join(f'      <a href="{r}{h}"{cur if h == current else ""}>{l}</a>' for h, l in NAV)
    out = f'''<!DOCTYPE html>
<html lang="en">
<head>
{GOOGLE_ANALYTICS}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="author" content="Dr. Philip J. Fischer">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}{og_image}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="{r}assets/img/ebooleant-mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Franklin:wght@500;600;700&family=Roboto:ital,wght@0,400;0,500;0,700;1,400&display=swap">
<link rel="stylesheet" href="{r}assets/css/site.css?v={CSS_V}">
{METRICOOL}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>

<header class="site-header">
  <div class="header-in">
    <a class="wordmark" href="{r or './'}">Dr. Philip Fischer</a>
    <nav class="nav" aria-label="Main">
{nav}
      {SOCIAL_HEAD}
      <a class="btn btn-primary btn-sm" href="{r}speaking/#book">Book Phil</a>
    </nav>
    <button class="menu-btn" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
  </div>
</header>

<main id="main">
{body.replace('{r}', r).replace('{ROOT}', r)}
</main>

<section class="signup-band" id="signup">
  <div class="wrap">
    <div class="signup-box">
      <div>
        <h2>Get Phil’s occasional notes by email</h2>
        <p>{SIGNUP_LINE}</p>
      </div>
      <form class="signup-form" action="{SIGNUP_URL}" method="post" data-source="box" aria-label="Newsletter signup">
        <input type="email" name="email" placeholder="your@email.com" aria-label="Email address" autocomplete="email" required>
        <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button class="btn btn-primary" type="submit">Sign up</button>
        <p class="signup-msg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<aside class="signup-pop" id="signup-pop" hidden aria-label="Newsletter signup">
  <button class="pop-x" type="button" aria-label="Close">&times;</button>
  <h2>Get Phil’s occasional notes by email</h2>
  <p>{SIGNUP_LINE}</p>
  <form class="signup-form" action="{SIGNUP_URL}" method="post" data-source="pop-up">
    <input type="email" name="email" placeholder="your@email.com" aria-label="Email address" autocomplete="email" required>
    <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <button class="btn btn-primary" type="submit">Sign up</button>
    <p class="signup-msg" role="status" aria-live="polite"></p>
  </form>
</aside>

<footer class="site-footer">
  <div class="wrap">
    <p class="foot-main"><a href="mailto:info@ebooleant.com">info@ebooleant.com</a></p>
    {SOCIAL_FOOT}
    <p class="foot-small"><span class="ebool"><img src="{r}assets/img/ebooleant-mark.png" alt="" width="20" height="20">eBooleant Consulting LLC</span> · <a href="{r}contact/">Contact</a> · <a href="{r}privacy/">Privacy</a> · Not investment, tax or financial advice · © <span id="yr">2026</span></p>
  </div>
</footer>

<script src="{r}assets/js/site.js?v={CSS_V}"></script>
</body>
</html>
'''
    dest = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, 'w', encoding='utf8', newline='\n') as f:
        f.write(out)


def head(title, sub=''):
    # pages with no subtitle keep an empty line, so the gray box is the same height on every page
    s = f'\n    <p class="page-sub">{sub}</p>' if sub else '\n    <p class="page-sub" aria-hidden="true">&nbsp;</p>'
    return f'''<section class="page-head">
  <div class="wrap">
    <h1>{title}</h1>{s}
  </div>
</section>'''


YT_CHANNEL = 'https://www.youtube.com/channel/UCXz87T1hJxecJvtcNn7BaHg'
VIDEOS = [
  ('local:phil-tahiti', 'A quick take on AI from Tahiti', '0:38'),
  ('j94QxmomuLQ', "A quick take on AI and the world's future", '0:44'),
  ('8KRmE4M20wQ', 'A quick take on AI and nature', '0:34'),
  ('Hl43-lrn5s8', 'A quick take on the future of AI', '0:39'),
  ('WoSEEWaSywU', 'A quick take on AI from Boston', '0:58'),
]
def video_card(vid, title, dur):
    if vid.startswith('local:'):
        n = vid[6:]
        return (f'<figure class="vid vid-feature"><button class="vid-play" type="button" data-src="{{r}}assets/video/{n}.mp4" aria-label="Play video: {title}">'
                f'<img src="{{r}}assets/video/{n}-poster.jpg" alt="" loading="lazy" width="960" height="540">'
                f'<span class="vid-btn" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M8 5v14l11-7z" fill="#fff"/></svg></span>'
                f'<span class="vid-dur">{dur}</span></button><figcaption>{title}</figcaption></figure>')
    return (f'<figure class="vid"><button class="vid-play" type="button" data-yt="{vid}" aria-label="Play video: {title}">'
            f'<img src="https://i.ytimg.com/vi/{vid}/hqdefault.jpg" alt="" loading="lazy" width="480" height="360">'
            f'<span class="vid-btn" aria-hidden="true"><svg viewBox="0 0 24 24" width="26" height="26"><path d="M8 5v14l11-7z" fill="#fff"/></svg></span>'
            f'<span class="vid-dur">{dur}</span></button><figcaption>{title}</figcaption></figure>')

def label(text):
    return f'<h2 class="label">{text}</h2>'


def card(href, img, title, text, more, img_pos='50% 50%', ext=False, tag=''):
    tgt = ' target="_blank" rel="noopener"' if ext else ''
    tg = f'<span class="card-tag card-tag-end">{tag}</span>' if tag else ''
    im = f'<div class="card-img"><img src="{img}" alt="" loading="lazy" style="object-position:{img_pos}"></div>' if img else ''
    if img: tag = ''  # badge goes under the description so titles line up
    if '<a ' in text:  # card text holds its own link: card is a div, main link stretched over it
        return f'''      <div class="card card-stretch">
        {im}
        <div class="card-body">{f'<span class="card-tag">{tag}</span>' if tag else ''}<h3><a class="card-link" href="{href}"{tgt}>{title}</a></h3><p>{text}</p>{tg if img else ''}</div>
      </div>'''
    return f'''      <a class="card" href="{href}"{tgt}>
        {im}
        <div class="card-body">{f'<span class="card-tag">{tag}</span>' if tag else ''}<h3>{title}</h3><p>{text}</p>{tg if img else ''}</div>
      </a>'''


def art_card(a, r='{r}'):
    return card(f'{r}articles/{a["slug"]}/', f'{r}{a["thumb"]}', esc(a['title']), esc(a['excerpt']), 'Read')


# ======================================================== HOME
CREDS = ['Bank of America Merrill Lynch', 'Institutional Investor', 'McGraw-Hill Author',
         'Library of Congress', 'U.S. Congress (invited testimony)', 'Forbes Finance Council']
home = f'''<section class="hero">
  <svg class="hero-corner" viewBox="0 0 400 400" aria-hidden="true" focusable="false">
    <circle cx="200" cy="200" r="78" fill="#8D5FFF"/>
    <g fill="none" stroke="#C2B4FB" stroke-width="3"><circle cx="200" cy="200" r="104"/><circle cx="200" cy="200" r="128"/><circle cx="200" cy="200" r="152"/></g>
  </svg>
  {SOCIAL_HERO}
  <div class="hero-in">
    <div class="hero-photo"><div class="hero-figure">
      <svg class="hero-rings" viewBox="0 0 1100 876" aria-hidden="true" focusable="false">
        <defs><radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#2C4A66"/><stop offset=".55" stop-color="#173650"/><stop offset="1" stop-color="#031F2F" stop-opacity="0"/></radialGradient></defs>
        <ellipse cx="700" cy="470" rx="520" ry="470" fill="url(#glow)"/>
      </svg>
      <picture><source srcset="{{r}}assets/img/phil-keywest-cutout.webp?v=4" type="image/webp"><img src="{{r}}assets/img/phil-keywest-cutout.png?v=4" alt="Dr. Philip Fischer" width="1100" height="876"></picture>
    </div></div>
    <div class="hero-text">
      <span class="eyebrow">AI + SciFi Keynote Speaker</span>
      <h1>Hello, I’m <span class="nw">Dr. Philip Fischer.</span></h1>
      <span class="rule" aria-hidden="true"></span>
      <p class="tagline"><span class="tl1">Predicting the future is easier</span> if it’s already here.</p>
      <p>That’s my guiding principle for 2027. It follows directly from the foundational concepts I laid out in my new book, <em class="book-title">You Are AI’s Best Friend From Olives to Algorithms: A Human Guide.</em></p>
      <p>Extrapolating what we already see in AI is critical to living with it.</p>
      <div class="hero-cta">
        <a class="btn btn-primary" href="{{r}}speaking/#book">Book Phil to speak</a>
        <a class="btn btn-outline" href="{{r}}about/#consulting">Consult on AI &amp; markets</a>
      </div>
      <a class="arrow-link" href="{{r}}books/">See the book</a>
    </div>
  </div>
  <div class="hero-creds">
    <div class="wrap">
      <span class="eyebrow">Experience &amp; Recognition</span>
      <ul class="cred-list">
{chr(10).join(f"        <li>{c}</li>" for c in CREDS)}
      </ul>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    {label('News')}
    <div class="cards">
{card('{r}speaking/', '{r}assets/img/holographic-ai.jpg', 'Thinking about the Future', 'Science fiction imagines the future; AI increasingly makes it real.', 'Learn more', '50% 18%')}
{card('{r}books/', '{r}assets/img/olive-branch-hero.png', 'The new book', 'Not threat, not miracle: the real opportunity comes when humans and AI collaborate, each bringing its own strengths.', 'Learn more', '30% 80%')}
      <div class="card x-card">
        <div class="x-head"><h3>Phil on X</h3><a href="https://x.com/{X_HANDLE}" target="_blank" rel="noopener">@{X_HANDLE}</a></div>
        <div class="x-feed"><a class="twitter-timeline" data-height="460" data-chrome="noheader nofooter noborders transparent" data-dnt="true" href="https://twitter.com/{X_HANDLE}">Posts by @{X_HANDLE}</a></div>
        <a class="more" href="https://x.com/{X_HANDLE}" target="_blank" rel="noopener">Follow on X</a>
      </div>
    </div>

    <div class="label-row">{label('Videos')}<a class="arrow-link" href="{YT_CHANNEL}" target="_blank" rel="noopener">More on YouTube</a></div>
    <div class="vids">
{chr(10).join(video_card(*v) for v in VIDEOS)}
    </div>

    {label('Latest articles')}
    <div class="cards">
{chr(10).join(art_card(a) for a in ARTS[:3])}
    </div>
  </div>
</section>'''
home += '\n<script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>'
page('index.html', 'Dr. Philip Fischer · AI &amp; Science-Fiction Keynote Speaker',
     'Dr. Philip J. Fischer is an AI and science-fiction keynote speaker who pairs decades of speculative fiction with a career as a research analyst and strategist.', home)

# ======================================================== SPEAKING
BOOK_LINK = f'<a href="{MP}you-are-ais-best-friend.html" target="_blank" rel="noopener"><em>You Are AI’s Best Friend — From Olives to Algorithms: A Human Guide</em></a>'
speaking = f'''{head('Speaking', 'Where science fiction meets artificial intelligence')}

<section class="section tight-top">
  <div class="wrap split">
    <div class="prose">
      <h2 class="h-sec">Thinking about the Future</h2>
      <p>Science fiction imagines the future; AI increasingly makes it real. Few speakers stand at that intersection like Dr. Philip Fischer, who pairs speculative fiction with a career as a fixed-income strategist and research analyst.</p>
      <p>In this engaging keynote, author and technologist Dr. Fischer explores AI from a refreshingly human perspective. Drawing from his new book, {BOOK_LINK}, he explains complex AI concepts in plain English, replacing fear and hype with practical insight and genuine curiosity. Inspired by the timeless traditions of Sicily and the rapid evolution of modern technology, his message is simple: the future belongs to people who learn to work with AI, not against it.</p>
      <p>Long before the AI revolution, his novels <a href="{MP}julia-and-the-dream-maker.html" target="_blank" rel="noopener"><em>Julia and the Dream Maker</em></a> and <a href="{MP}green-eyes-in-the-amazon.html" target="_blank" rel="noopener"><em>Green Eyes in the Amazon</em></a> explored intelligence, identity, and technology, asking not just what advanced intelligence might become, but how it reshapes our relationships, our society, and ourselves. They anticipated questions now central to AI.</p>
      <p>This talk bridges both worlds. Fischer shows how science fiction serves as a laboratory for tomorrow’s ideas, and how today’s AI reveals which are becoming real. Understanding AI, he argues, takes not just technical knowledge but imagination.</p>
    </div>
    <figure class="figure-covers"><a href="{MP}you-are-ais-best-friend.html" target="_blank" rel="noopener"><img src="{{r}}assets/img/cover-you-are-ais-best-friend.jpg?v=2" alt="You Are AI’s Best Friend book cover"></a><a href="{MP}julia-and-the-dream-maker.html" target="_blank" rel="noopener"><img src="{{r}}assets/img/cover-julia-and-the-dream-maker.jpg" alt="Julia and the Dream Maker book cover"></a></figure>
  </div>
</section>

<section class="section tight-top">
  <div class="wrap">
    {label('What audiences leave with')}
    <ul class="ticks">
      <li>A clear view of how science fiction shaped the AI era</li>
      <li>How AI is fulfilling, and sometimes challenging earlier writers’ predictions</li>
      <li>Why the partnership of human creativity and machine intelligence may be a defining story of this century</li>
    </ul>

    {label('Formats')}
    <div class="cards">
      <div class="card plain"><div class="card-body"><h3>Keynotes &amp; Commentary</h3><p>Keynote conversations, speeches, and commentary on AI as a cultural, moral, and economic force.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Roundtable Facilitation</h3><p>Facilitator for roundtables linking technology, policy, and society for leaders shaping what comes next.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Business, Science &amp; Literature</h3><p>Presentations showing how science fiction has long been preparing us for a life with AI.</p></div></div>
    </div>

    {label('Questions Phil takes on')}
    <p class="prose intro">Dr. Fischer helps leaders interpret these transformations, linking economic foresight with technological insight:</p>
    <ul class="ticks two-col">
      <li>How does AI reshape growth and governance?</li>
      <li>How can it serve human flourishing, not just efficiency?</li>
      <li>What new assets (data, talent, and ethics) create advantage?</li>
      <li>How can institutions stay human-centered as systems learn and decide?</li>
    </ul>

    {label('Where Phil has spoken')}
    <div class="cards four spoken">
      <div class="card plain"><div class="card-body"><p class="spoken-year">2020</p><h3>U.S. House Ways &amp; Means Committee</h3><p>Invited witness, <a href="https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=110410" target="_blank" rel="noopener">Paving the Way for Funding and Financing Infrastructure Investments</a></p></div></div>
      <div class="card plain"><div class="card-body"><p class="spoken-year">2018</p><h3>National Federation of Municipal Analysts</h3><p>Panelist, “The Amazon Effect on Public Finance,” <a href="https://www.nfma.org/assets/documents/education/ac18/ac18program4.pdf" target="_blank" rel="noopener">35th Annual Conference</a>, Coronado, California</p></div></div>
      <div class="card plain"><div class="card-body"><p class="spoken-year">2015</p><h3>Federal Reserve Bank of Boston</h3><p>Invited speaker, <a href="https://www.bostonfed.org/economic/conf/municipal-finance-2015/speakers/index.htm#fischer" target="_blank" rel="noopener">Municipal Finance Conference</a></p></div></div>
      <div class="card plain"><div class="card-body"><p class="spoken-year">2004</p><h3>Development Research Center, China</h3><p>Spoke on the potential size of China’s municipal bond market at an event of the State Council’s think tank (<a href="https://web.archive.org/web/20040514201910/https://news.xinhuanet.com/english/2004-04/15/content_1420697.htm" target="_blank" rel="noopener">Xinhua</a>, <a href="https://web.archive.org/web/20050121201933/http://www.chinadaily.com.cn:80/english/doc/2004-04/15/content_323493.htm" target="_blank" rel="noopener">China Daily</a>)</p></div></div>
    </div>
    <p class="quoted-in"><span>Interviewed and quoted in</span> <a href="https://web.archive.org/web/20160307165921/http://www.bloomberg.com/news/articles/2013-06-06/phil-fischer-to-become-bank-of-america-s-muni-research-head-1-" target="_blank" rel="noopener">Bloomberg</a> · <a href="https://www.bondbuyer.com/video/muni-spotlight-philip-fischer" target="_blank" rel="noopener">The Bond Buyer</a> · <a href="https://www.risk.net/derivatives/structured-products/1518984/big-interview-philip-fischer" target="_blank" rel="noopener">Risk</a> · <a href="https://web.archive.org/web/20050121201933/http://www.chinadaily.com.cn:80/english/doc/2004-04/15/content_323493.htm" target="_blank" rel="noopener">China Daily</a> · <a href="https://www.forbes.com/councils/forbesfinancecouncil/2021/12/14/15-ways-30-somethings-can-make-faster-progress-on-building-savings/" target="_blank" rel="noopener">Forbes</a></p>

    <div class="action-band">
      <a href="{{r}}{DATA['brochure']}" target="_blank" rel="noopener">Download the brochure (PDF)</a>
      <span>Email Phil: <a href="{BOOK_MAIL}">info@ebooleant.com</a></span>
    </div>
    <div class="book-label" id="book">{label('Speaking inquiries')}</div>
    <div class="book-box">
      <h2>Book Phil to speak</h2>
      <p class="book-lead">Tell us about your event and Phil will get back to you.</p>
      <form class="book-form" action="{SIGNUP_URL}" method="post" novalidate>
        <input type="text" name="website" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <label>Your name *<input type="text" name="name" autocomplete="name" required></label>
        <label>Email *<input type="email" name="email" autocomplete="email" required></label>
        <label>Organization<input type="text" name="org" autocomplete="organization"></label>
        <label>Event date<input type="text" name="date" placeholder="e.g. June 2027"></label>
        <label>Location<input type="text" name="location" placeholder="City, or virtual"></label>
        <label>Audience size<select name="audience"><option value="">Choose one</option><option>Under 50</option><option>50–200</option><option>200–500</option><option>500+</option><option>Not sure yet</option></select></label>
        <label>Format<select name="format"><option value="">Choose one</option><option>Keynote</option><option>Panel</option><option>Workshop</option><option>Fireside chat</option><option>Virtual</option><option>Other</option></select></label>
        <label>Budget<select name="budget"><option value="">Choose one</option><option>Under $5,000</option><option>$5,000–$10,000</option><option>$10,000–$20,000</option><option>$20,000+</option><option>Not sure yet</option></select></label>
        <label class="book-wide">Message<textarea name="message" rows="5" placeholder="Topic, audience, anything else Phil should know"></textarea></label>
        <div class="book-wide book-send"><button class="btn btn-primary" type="submit">Send inquiry</button><p class="book-msg" role="status" aria-live="polite"></p></div>
      </form>
    </div>
  </div>
</section>'''
page('speaking/index.html', 'Speaking · Dr. Philip Fischer',
     'Science fiction imagines the future; AI increasingly makes it real. Book Dr. Philip Fischer to speak at your event.', speaking, 'speaking/')

# ======================================================== BOOKS
books = f'''{head('Books', 'Fiction, finance &amp; the future')}

<section class="section tight-top">
  <div class="wrap feature-book">
    <a href="{BOOK_URL}" target="_blank" rel="noopener"><img src="{{r}}assets/img/cover-you-are-ais-best-friend.jpg?v=2" alt="You Are AI’s Best Friend book cover" width="800" height="1200"></a>
    <div class="prose">
      <h2 class="h-sec">You Are AI’s Best Friend <span class="new">(new)</span></h2>
      <p class="sub">From Olives to Algorithms: A Human Guide</p>
      <p>Dr. Fischer’s writing explores the evolving dialogue between intelligence and humanity. In his latest book, he reveals how artificial intelligence, in all its dimensions, is transforming what it means to think, create, and be human.</p>
      <p>His newest book (with Linda Marie Fischer) turns from imagining the future to living in it. Not threat, not miracle: the real opportunity comes when humans and AI collaborate, each bringing its own strengths.</p>
      <div class="btn-row">
        <a class="btn btn-outline" href="{MP}you-are-ais-best-friend.html" target="_blank" rel="noopener">Learn more</a>
        <a class="btn btn-primary" href="{BOOK_URL}" target="_blank" rel="noopener">Buy the book</a>
      </div>
      <p class="downloads">Download: <a href="{{r}}assets/files/you-are-ais-best-friend-flyer.pdf" target="_blank" rel="noopener">Book flyer (PDF)</a> <span aria-hidden="true">·</span> <a href="{{r}}assets/files/you-are-ais-best-friend-trade-sheet.pdf" target="_blank" rel="noopener">Trade sell sheet (PDF)</a></p>
    </div>
  </div>
</section>

<section class="section tight-top">
  <div class="wrap">
    {label('Earlier books')}
    <div class="cards book-cards">
{card(MP + 'julia-and-the-dream-maker.html', '{r}assets/img/cover-julia-and-the-dream-maker.jpg', 'Julia and the Dream Maker', 'A near-future science-fiction thriller in which AI, machine consciousness, genetic engineering, and transhumanism propel society to another level.', 'Learn more', ext=True)}
{card(MP + 'green-eyes-in-the-amazon.html', '{r}assets/img/cover-green-eyes-in-the-amazon.jpg', 'Green Eyes in the Amazon', 'A science-versus-religion thriller in which Julia, the first of a new species, enters the Amazon, where artificial life, faith, and discovery collide.', 'Learn more', ext=True)}
{card('https://www.mheducation.com/highered/mhp/product/investing-municipal-bonds-how-balance-risk-reward-success-todays-bond-market', '{r}assets/img/cover-investing-in-municipal-bonds.jpg', 'Investing in Municipal Bonds', 'Published by McGraw-Hill, <em>How to Balance Risk and Reward for Success in Today’s Bond Market</em> was widely read on Wall Street and translated into <a href="https://www.amazon.com.br/dp/7121245604" target="_blank" rel="noopener">Chinese</a>.', 'Learn more', ext=True)}
    </div>
  </div>
</section>

<section class="section tight-top">
  <div class="wrap">
    {label('Municipal bonds, explained')}
    <div class="vids vids-solo">
{video_card('local:muni-bonds', 'How municipal bonds work', '1:12')}
    </div>
  </div>
</section>'''
page('books/index.html', 'Books · Dr. Philip Fischer',
     'Books by Dr. Philip Fischer: You Are AI’s Best Friend, Julia and the Dream Maker, Green Eyes in the Amazon, and Investing in Municipal Bonds.', books, 'books/')

# ======================================================== FOR ADVISORS
advisors = f'''{head('For Advisors', 'Be the advisor who’s ahead on AI')}

<section class="section tight-top">
  <div class="wrap feature-book">
    <a href="{BOOK_URL}" target="_blank" rel="noopener"><img src="{{r}}assets/img/cover-you-are-ais-best-friend.jpg?v=2" alt="You Are AI’s Best Friend book cover" width="800" height="1200"></a>
    <div class="prose">
      <p class="lead-p">Give your best clients a book that deals with what everyone’s asking about.</p>
      <h2 class="h-sub">A gift that makes you look forward-thinking</h2>
      <p>Every client is asking about AI right now, and most feel anxious or lost. <a href="{BOOK_URL}" target="_blank" rel="noopener"><em>You Are AI’s Best Friend</em></a> is a warm, plain-English guide with no hype, no fear, and no jargon. It turns anxiety into curiosity and confidence. Handing it to a client positions you as the advisor who helps them navigate the biggest topic of the year.</p>
      <h2 class="h-sub">About the author</h2>
      <p>Philip Fischer, PhD, spent his career at the highest levels of Wall Street research, where he was Managing Director, Head of Municipal Bond Research and Indices, and Fixed Income Strategist at Bank of America Merrill Lynch. In this book he trades the jargon of both finance and technology for a genuinely human take on AI. That credibility is exactly why the book lands with sophisticated clients. It’s a finance leader’s guide, not a technologist’s.</p>
    </div>
  </div>
</section>

<section class="section tight-top">
  <div class="wrap">
    {label('Three ways wealth firms use it')}
    <div class="cards">
      <div class="card plain"><div class="card-body"><h3>Client appreciation</h3><p>A memorable, on-brand thank-you or holiday gift that keeps you top of mind.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Seminars &amp; events</h3><p>The perfect registration gift or leave-behind for an “AI &amp; your money” client event.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Prospecting &amp; referrals</h3><p>A gift that starts conversations and sets you apart.</p></div></div>
    </div>

    {label('Make it your firm’s')}
    <ul class="ticks">
      <li><strong>Custom firm-branded bookplate or insert</strong>: your logo, your message.</li>
      <li><strong>Volume pricing on bulk orders, with turnkey fulfillment</strong>: low lift for your team.</li>
      <li><strong>Optional author Q&amp;A</strong>: a private virtual fireside chat with Phil for your top clients (larger orders).</li>
    </ul>
    <p class="note">Priced to sit comfortably within FINRA gift limits and typical firm gift policies.</p>

    <div class="action-band">
      <span>Reserve a bulk order: <a href="mailto:info@mintedprose.com?subject=Bulk%20order%20inquiry">info@mintedprose.com</a></span>
      <a href="{MP}you-are-ais-best-friend.html" target="_blank" rel="noopener">Learn more at mintedprose.com</a>
    </div>
  </div>
</section>'''
if ADVISORS_PAGE: page('advisors/index.html', 'For Advisors · Dr. Philip Fischer',
     'You Are AI’s Best Friend for wealth management teams and family offices: client gifts, events, and bulk orders.', advisors, 'advisors/')

# ======================================================== ECONOMIC PERSPECTIVES (archive of PDFs, 2010–2013)
EP = [  # (volume, number, date, title); files are assets/files/economic-perspectives/vol-V-no-NN.pdf
  (1, 1, 'November 14, 2010', 'BABling about Efficiency: Regulation and the Muni Market'),
  (2, 1, 'March 23, 2011', 'State and Local Pensions: A Taxing Issue'),
  (2, 2, 'April 19, 2011', 'Flower Bonds Redux: A Sermon on Subsidy Bonds'),
  (2, 3, 'April 26, 2011', 'The Fed Weighs in on Muni Credit'),
  (2, 4, 'May 3, 2011', 'Closing Out Tax Season: State Differentials'),
  (2, 5, 'May 12, 2011', 'A Natural Growth Index'),
  (2, 6, 'May 24, 2011', 'Unicorn Pricing in Public Pensions'),
  (2, 7, 'June 8, 2011', 'Rising State Revenue Redux'),
  (2, 8, 'June 16, 2011', 'Pension Problems Passing?'),
  (2, 9, 'July 6, 2011', 'Eliminating Tax-Exempt Munis: Can They? Should They?'),
  (2, 10, 'July 19, 2011', 'Another Look at State Unemployment'),
  (2, 11, 'July 27, 2011', 'The States: Betwixt and Between'),
  (2, 12, 'August 1, 2011', 'Now What?'),
  (2, 13, 'August 15, 2011', 'No Panicked Investors?'),
  (2, 14, 'September 12, 2011', 'Are Muni Investors So Special?'),
  (2, 15, 'September 19, 2011', 'Relative Value: A Behavioral Index'),
  (2, 16, 'October 13, 2011', 'Counting to 250'),
  (2, 17, 'October 31, 2011', 'The States and the Super Committee'),
  (2, 18, 'November 14, 2011', 'Social Experiments: The Muni Market'),
  (2, 19, 'December 5, 2011', 'Rollover Risk Rolling On'),
  (2, 20, 'December 21, 2011', 'The EU Crisis and the States'),
  (3, 1, 'January 19, 2012', 'A Snapshot of the Tax Debate'),
  (3, 2, 'February 21, 2012', 'Handicapping Taxes in 2013'),
  (3, 3, 'March 10, 2012', 'Missing the Boat on Muni Risk'),
  (3, 4, 'April 2, 2012', 'Stocks Won’t Solve State Budget Problems'),
  (3, 5, 'April 30, 2012', 'Trivializing Muni Bankruptcy'),
  (3, 6, 'June 4, 2012', 'Growth Versus Austerity in US States'),
  (3, 7, 'July 12, 2012', 'Education, Unemployment, and the States'),
  (3, 8, 'August 9, 2012', 'Internet Taxation: Over the Fiscal Cliff'),
  (3, 9, 'September 4, 2012', 'Municipal Defaults: A Non-Systemic Non-Event'),
  (3, 10, 'October 22, 2012', 'Muni Cheapness and Moral Hazard'),
  (3, 11, 'December 17, 2012', 'The Blue State Tax Crunch'),
  (4, 1, 'February 13, 2013', 'Tax Expenditures: Not the Same as Tax Revenue'),
  (4, 2, 'March 13, 2013', 'Oil and Equality: Fracking Our Way to Independence'),
]
_ep_vols = []
for _v in sorted({e[0] for e in EP}, reverse=True):  # newest first, like the Articles list
    _items = [e for e in EP if e[0] == _v][::-1]
    _yrs = sorted({e[2][-4:] for e in _items})
    _li = '\n'.join(f'        <li><a href="{{r}}assets/files/economic-perspectives/vol-{v}-no-{n:02d}.pdf" target="_blank" rel="noopener"><span class="ep-no">No. {n}</span> {t}</a> <span class="ep-date">{d}</span></li>' for v, n, d, t in _items)
    _ep_vols.append(f'      <h2 class="label">Volume {_v} · {"–".join(_yrs)}</h2>\n      <ol class="ep-list">\n{_li}\n      </ol>')
ep_page = (f"{head('Economic Perspectives', f'{len(EP)} research notes by Dr. Philip Fischer, 2010–2013')}\n"
  '<section class="section tight-top">\n  <div class="wrap">\n'
  '    <p class="ep-intro">Before AI, Phil wrote <em>Economic Perspectives</em> for eBooleant Consulting: short research notes on municipal bonds, state finances, taxes, and the Fed. Each issue opens as a PDF.</p>\n'
  + '\n'.join(_ep_vols) + '\n  </div>\n</section>')
page('articles/economic-perspectives/index.html', 'Economic Perspectives, 2010–2013 · Dr. Philip Fischer',
     'Economic Perspectives: research notes by Dr. Philip Fischer for eBooleant Consulting on municipal bonds, state finances, taxes, and the Fed, 2010–2013.', ep_page, 'articles/')

# ======================================================== ARTICLES (list)
chips = '<a class="chip" href="./" data-topic="all">All</a>' + ''.join(
    f'<a class="chip" href="?topic={s}" data-topic="{s}">{esc(n)}</a>' for s, n in TOPICS)
rows = '\n'.join(f'''      <li class="art-row" data-topic="{TOPIC_SLUG[a['topic']]}">
        <a href="{{r}}articles/{a['slug']}/">
          <img src="{{r}}{a['thumb']}" alt="" loading="lazy" width="640" height="400">
          <div><h3>{esc(a['title'])}</h3><p class="meta">{esc(a['topic'])} · {nice_date(a['date'])} · {a['minutes']} min read</p><p class="ex">{esc(a['excerpt'])}</p></div>
        </a>
      </li>''' for a in ARTS)
articles = f'''{head('Articles', f'{len(ARTS) + len(EP)} thought pieces since {min(ARTS[-1]["date"][:4], min(e[2][-4:] for e in EP))}, newest first')}

<section class="section tight-top">
  <div class="wrap">
    <nav class="chips" aria-label="Topics">{chips}</nav>
    <ol class="art-rows">
{rows}
    </ol>
    <p class="pager" hidden></p>
    <p class="ep-more">Earlier research: <a href="{{r}}articles/economic-perspectives/"><em>Economic Perspectives</em>, 2010–2013</a> ({len(EP)} issues, PDF)</p>
  </div>
</section>'''
page('articles/index.html', 'Articles · Dr. Philip Fischer',
     'Articles by Dr. Philip Fischer on AI, the Fed and the economy, crypto and digital money, states and municipal bonds, and Forbes Q&As.', articles, 'articles/')

# ======================================================== ONE ARTICLE (x100)
AUTHOR = '''<aside class="author-box">
  <img src="{r}assets/img/portrait.jpg?v=2" alt="Dr. Philip Fischer" width="96" height="96">
  <div>
    <h2>About the author</h2>
    <p>Dr. Philip Fischer spent his career at the center of financial markets. Today, through eBooleant Consulting LLC, he turns that same discipline on artificial intelligence economics, ethics and human implications.</p>
    <a class="arrow-link" href="{r}about/">Full bio</a>
  </div>
</aside>'''
for i, a in enumerate(ARTS):
    older = ARTS[i + 1] if i + 1 < len(ARTS) else None
    newer = ARTS[i - 1] if i > 0 else None
    same = [b for b in ARTS if b['topic'] == a['topic'] and b['slug'] != a['slug']]
    pos = next((k for k, b in enumerate(same) if b['date'] <= a['date']), 0)
    more = (same[pos:] + same[:pos])[:3]
    ts = TOPIC_SLUG[a['topic']]
    fig = ''
    if a['image']:
        cap = f'<figcaption>{a["image_caption"]}</figcaption>' if a['image_caption'] else ''
        fig = f'<figure class="art-hero"><img src="{{r}}{a["image"]}" alt="{html.escape(a["image_alt"])}">{cap}</figure>'
    prev_l = f'<a href="{{r}}articles/{older["slug"]}/">← Previous article</a>' if older else '<span></span>'
    next_l = f'<a href="{{r}}articles/{newer["slug"]}/">Next article →</a>' if newer else '<span></span>'
    body = f'''<article class="article">
  <div class="wrap narrow">
    <p class="art-topic">Topic: <a href="{{r}}articles/?topic={ts}">{esc(a['topic'])}</a></p>
    <h1>{esc(a['title'])}</h1>
    <p class="meta">By Dr. Philip Fischer · {nice_date(a['date'])} · {a['minutes']} min read</p>
    {fig}
    <div class="art-body">
{a['html']}
    </div>
    {AUTHOR}
  </div>
</article>

<section class="section tight-top more-on">
  <div class="wrap">
    {label('More on ' + esc(a['topic']))}
    <div class="cards">
{chr(10).join(art_card(b) for b in more)}
    </div>
    <div class="prev-next narrow">{prev_l}{next_l}</div>
  </div>
</section>'''
    page(f'articles/{a["slug"]}/index.html', f'{esc(a["title"])} · Dr. Philip Fischer', a['excerpt'], body, 'articles/',
         og_image=a['image'] or 'assets/hero.jpg')

# ======================================================== ABOUT
BBG = 'https://www.bloomberg.com/news/articles/2013-06-06/phil-fischer-to-become-bank-of-america-s-muni-research-head-1-'
about = f'''{head('About', 'Decades-long thinker')}

<section class="section tight-top">
  <div class="wrap split">
    <div class="prose">
      <ul class="about-headline" aria-label="At a glance"><li>Former Wall Street Fixed Income Strategist</li><li>Five Decades of Market Cycles</li><li>Available as a Visiting Strategist</li><li>For Firms That Want Someone Who Has Seen This Before</li></ul>
      <p>Dr. Philip Fischer spent his career at the center of financial markets. As Managing Director, Head of Municipal Bond Research and Indices, and Fixed Income Strategist at Bank of America Merrill Lynch, he advised institutions on some of the market’s most complex questions and built a reputation for rigor over noise.</p>
      <p>Today, through eBooleant Consulting LLC, he turns that same discipline on artificial intelligence economics, ethics and human implications. His organizing principle took shape, of all places, in a Sicilian olive grove, where farmers who had adopted automation across generations had never once let it take charge. AI, he argues, should work the same way: a tool in human hands, never the reverse.</p>
      <p>That conviction runs through his book, <a href="{MP}you-are-ais-best-friend.html" target="_blank" rel="noopener"><em>You Are AI’s Best Friend From Olives to Algorithms: A Human Guide</em></a>, written with Linda Marie Fischer and published by Minted Prose on June 30, 2026. Drawing on travels from Greece to Cuba, China, and Namibia, and on interviews with professionals across fields, it offers not a manual of tactics but a way of deciding what to do in the age of AI.</p>
    </div>
    <figure class="portrait-fig"><img src="{{r}}assets/img/portrait.jpg?v=2" alt="Portrait of Dr. Philip Fischer" width="428" height="428"></figure>
  </div>
</section>

<section class="section tight-top">
  <div class="wrap">
    {label('Recognition')}
    <div class="cards four">
      <div class="card plain"><div class="card-body"><h3>Award of Excellence</h3><p><a href="https://www.nfma.org/assets/documents/v13n02.pdf" target="_blank" rel="noopener">National Federation of Municipal Analysts, 2003</a></p></div></div>
      <div class="card plain"><div class="card-body"><h3>All-America Team</h3><p>2003 All-America Fixed-Income Research Team, Institutional Investor. The Merrill Lynch team he led also ranked in Municipals Strategy: <a href="https://www.institutionalinvestor.com/article/2btfmhldbsr79wz5m1340/home/the-2001-all-america-fixed-income-research-team" target="_blank" rel="noopener">first team in 2001</a>, <a href="https://www.institutionalinvestor.com/article/2btfwiiceflnasr4904jk/home/the-2007-all-america-fixed-income-research-team" target="_blank" rel="noopener">second team in 2007</a>.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Smith’s All-Star, 2001–2009</h3><p>First team, Municipal Strategist, every year from 2001 through 2009, Smith’s Research &amp; Gradings</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Smith’s Lifetime Achievement</h3><p>Lifetime Achievement Award from Smith’s Research &amp; Gradings in 2016; All-Star Teams 2014 through 2018, including first team, Sell-Side Director of Research, 2018</p></div></div>
      <div class="card plain"><div class="card-body"><h3>House testimony</h3><p>House Ways &amp; Means Committee Hearing: <a href="https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=110410" target="_blank" rel="noopener">Paving the Way for Funding and Financing Infrastructure Investments</a>, January 29, 2020</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Federal Reserve Bank of Boston</h3><p>Invited speaker, <a href="https://www.bostonfed.org/economic/conf/municipal-finance-2015/speakers/index.htm#fischer" target="_blank" rel="noopener">2015 Municipal Finance Conference</a></p></div></div>
      <div class="card plain"><div class="card-body"><h3>U.S. Patent</h3><p>Co-inventor, <a href="https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/7689493" target="_blank" rel="noopener">U.S. Patent 7,689,493, Methods for Asset Index Pricing</a>, assigned to Merrill Lynch, 2010</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Encyclopedia of Science Fiction</h3><p><a href="https://sf-encyclopedia.com/entry/fischer_p_j" target="_blank" rel="noopener">Author entry</a>. His first novel was reviewed in Science Books &amp; Films, published by the American Association for the Advancement of Science.</p></div></div>
    </div>

    {label('Career')}
    <ul class="ticks two-col">
      <li><strong>Bank of America Merrill Lynch, 2013–2019:</strong> Head of municipal research; retired 2019; by 2018, Managing Director and Head of Fixed Income and Municipal Bond Strategy, Global Research</li>
      <li><strong>eBooleant Consulting LLC, founded 2009:</strong> quantitative and policy analysis of fixed-income markets</li>
      <li><strong>Merrill Lynch, 1987–2009:</strong> Head of Municipals &amp; Indices, Global Research</li>
      <li><strong>Citicorp Investment Bank:</strong> Vice President, Financial Analysis</li>
      <li><strong>Salomon Brothers:</strong> Senior Research Analyst, municipal bonds</li>
      <li><strong>University at Albany, SUNY:</strong> Assistant Professor, finance and economics</li>
      <li><strong>University of Oregon:</strong> taught business law and finance</li>
      <li><strong>Mobil, Los Angeles:</strong> chemical engineer and economic planner</li>
    </ul>

    {label('Education &amp; boards')}
    <ul class="ticks two-col">
      <li>PhD, University of Oregon (<a href="https://alliance-uoregon.primo.exlibrisgroup.com/discovery/fulldisplay?context=L&amp;vid=01ALLIANCE_UO:UO&amp;search_scope=Everything&amp;tab=Rollup&amp;lang=en&amp;docid=alma99112972601852" target="_blank" rel="noopener">dissertation on the efficiency of the municipal bond market</a>)</li>
      <li>MBA in Finance, University of Oregon</li>
      <li>Juris Doctor, Loyola Law School, Los Angeles</li>
      <li><a href="https://oregondigital.org/concern/documents/fx71bb530" target="_blank" rel="noopener">BS in Chemical Engineering, Oregon State University</a></li>
      <li>Former board: Banc of America Preferred Funding Corporation</li>
      <li>Former member of the Forbes Finance Council</li>
    </ul>

    {label('Publications &amp; press')}
    <ul class="ticks two-col">
      <li><a href="https://www.mheducation.com/highered/mhp/product/investing-municipal-bonds-how-balance-risk-reward-success-todays-bond-market" target="_blank" rel="noopener"><em>Investing in Municipal Bonds: How to Balance Risk and Reward for Success in Today’s Bond Market</em></a> (McGraw-Hill, 2013), also published in <a href="https://www.amazon.com.br/dp/7121245604" target="_blank" rel="noopener">Chinese</a></li>
      <li><a href="https://doi.org/10.1177/002224297704100220" target="_blank" rel="noopener">“The FTC Improvement Act,”</a> with Gerald G. Udell, <em>Journal of Marketing</em>, 1977</li>
      <li>“Advance Refunding in Oregon—Policies and Procedures,” <em>Oregon Law Review</em>, 1978</li>
      <li>“Recent Trends in Municipal Revenue Bond Financing,” with Ronald Forbes and John Peterson, in <em>Efficiency in the Municipal Bond Market</em>, 1981</li>
      <li><a href="https://doi.org/10.1016/0148-6195(83)90026-7" target="_blank" rel="noopener">“Note: Advance Refunding and Municipal Bond Market Efficiency,”</a> <em>Journal of Economics and Business</em>, 1983</li>
      <li><a href="https://www.journals.uchicago.edu/doi/10.1086/MFJ35020081" target="_blank" rel="noopener">Comment on “Who Benefits from Tax-Exempt Bonds?”</a>, <em>Municipal Finance Journal</em>, 2014</li>
      <li><a href="https://www.risk.net/derivatives/structured-products/1518984/big-interview-philip-fischer" target="_blank" rel="noopener">“The Big Interview,” <em>Risk</em> magazine, 2008</a>; <a href="https://www.bondbuyer.com/video/muni-spotlight-philip-fischer" target="_blank" rel="noopener">video profile, <em>The Bond Buyer</em></a></li>
      <li>2004: spoke in China at an event hosted by the Development Research Center of the State Council, on the potential size of <a href="https://web.archive.org/web/20040514201910/https://news.xinhuanet.com/english/2004-04/15/content_1420697.htm" target="_blank" rel="noopener">China’s municipal bond market</a> (<a href="https://web.archive.org/web/20040514201910/https://news.xinhuanet.com/english/2004-04/15/content_1420697.htm" target="_blank" rel="noopener">Xinhua</a>, <a href="https://web.archive.org/web/20050121201933/http://www.chinadaily.com.cn:80/english/doc/2004-04/15/content_323493.htm" target="_blank" rel="noopener">China Daily</a>)</li>
      <li>Novels as P. J. Fischer: <a href="https://www.mintedprose.com/books/julia-and-the-dream-maker.html" target="_blank" rel="noopener"><em>Julia and the Dream Maker</em></a> (2003) and <a href="https://www.mintedprose.com/books/green-eyes-in-the-amazon.html" target="_blank" rel="noopener"><em>Green Eyes in the Amazon</em></a> (2009); children’s book <em>Grandma and Her Chocolate Labrador</em> (2014)</li>
      <li><em>You Are AI’s Best Friend—From Olives to Algorithms: A Human Guide</em> (2026), with Linda Marie Fischer, reviewed in the <a href="https://www.midwestbookreview.com/lbw/aug_26.htm#AIStudies" target="_blank" rel="noopener"><em>Midwest Book Review</em></a></li>
    </ul>
  </div>
</section>

<section class="section tight-top" id="consulting">
  <div class="wrap">
    {label('Work with eBooleant Consulting')}
    <div class="cards">
      <div class="card plain"><div class="card-body"><h3>AI advisory</h3><p>Dr. Fischer provides direction to organizations, helping to refine their mission in an era shaped by data, automation, and human values. His work centers on the alignment between people and algorithms, ethics and innovation, as well as purpose and performance.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Economic advisor</h3><p>Clients can benefit from the long and deep experience of eBooleant Consulting head Dr. Philip Fischer. His focus is on the interface between financial modeling capabilities and company needs, especially in AI applications.</p></div></div>
      <div class="card plain"><div class="card-body"><h3>Independent board member</h3><p>Dr. Philip Fischer previously served on the Banc of America Preferred Funding Corporation board and is now available for independent board positions. With AI being adopted widely and tech firms growing rapidly, board independence is critical.</p></div></div>
    </div>
    <div class="action-band">
      <span>Reach out: <a href="{CONSULT_MAIL}">info@ebooleant.com</a></span>
      <a class="btn btn-primary" href="{CONSULT_MAIL}">Consult on AI &amp; markets</a>
    </div>
  </div>
</section>'''
page('about/index.html', 'About · Dr. Philip Fischer',
     'Dr. Philip Fischer: former Managing Director and Head of Municipal Bond Research and Indices at Bank of America Merrill Lynch, author, and founder of eBooleant Consulting.', about, 'about/')

# ======================================================== SMALL PAGES (footer only)
contact = f'''{head('Contact')}
<section class="section tight-top">
  <div class="wrap prose">
    <ul class="contact-list">
      <li>Email: <a href="mailto:info@ebooleant.com">info@ebooleant.com</a></li>
      <li>LinkedIn: <a href="https://www.linkedin.com/in/philipjfischer" target="_blank" rel="noopener">linkedin.com/in/philipjfischer</a></li>
      <li>Facebook: <a href="https://www.facebook.com/drphilipfischer" target="_blank" rel="noopener">facebook.com/drphilipfischer</a></li>
      <li>X: <a href="https://x.com/{X_HANDLE}" target="_blank" rel="noopener">x.com/{X_HANDLE}</a></li>
    </ul>
  </div>
</section>'''
page('contact/index.html', 'Contact · Dr. Philip Fischer', 'Contact Dr. Philip Fischer.', contact)

privacy = f'''{head('Privacy')}
<section class="section tight-top">
  <div class="wrap prose privacy">
{DATA['privacy_html']}
  </div>
</section>'''
page('privacy/index.html', 'Privacy · Dr. Philip Fischer', 'Privacy policy.', privacy)

print('built', 5 + len(ARTS) + 3, 'pages')
