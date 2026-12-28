"""One-time move of the eBooleant (Ghost) articles onto drphilipfischer.com.

Reads Ghost's JSON export and the Ghost content zip, writes:
  _tools/articles.json          cleaned articles (used by build_site.py)
  assets/articles/...           article pictures (shrunk), videos
  assets/files/...              the speaking brochure PDF

Run:  python _tools/migrate_ghost.py <export.json> <ghost-content.zip>
Folders starting with "_" are not published by GitHub Pages.
"""
import io, json, os, re, sys, zipfile, html, datetime, urllib.parse
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPORT, ZIP = sys.argv[1], sys.argv[2]
data = json.load(open(EXPORT, encoding='utf8'))['db'][0]['data']
z = zipfile.ZipFile(ZIP)
znames = set(z.namelist())

tags = {t['id']: t['name'] for t in data['tags']}
pub = sorted([p for p in data['posts'] if p['type'] == 'post' and p['status'] == 'published'],
             key=lambda p: p['published_at'], reverse=True)
pub_ids = {p['id'] for p in pub}
post_tags = {}
for r in sorted(data['posts_tags'], key=lambda r: r.get('sort_order', 0)):
    if r['post_id'] in pub_ids:
        post_tags.setdefault(r['post_id'], []).append(tags[r['tag_id']])
slugs = {p['slug'] for p in pub}

# ---- the plan's 5 topics (38 Ghost tags folded down) ----
AI = {'Artificial Intelligence', 'Technology', 'Big Tech', 'Biometrics'}
CRYPTO = {'cryptocurrency', 'Crypto', 'Stablecoins', 'CBDC', 'Bitcoins'}
STATES = {'Municipal Bonds', 'Muni Bonds', 'State Governments', 'Budgets', 'State Tax', 'State Budgets',
          'California', 'Pandemics And Cities', 'Infrastructure', 'Public Finance', 'Rainy Day Funds',
          'City Unemployment', 'City Budgets', 'Wildfires', 'Floods', 'Earthquakes', 'Population Trends',
          'Demographics', 'Regional Economics', 'Urban Exodus', 'Local Tax', 'Ratings', 'State Deficits'}

def topic(p):
    t = set(post_tags.get(p['id'], []))
    if 'Forbes Finance Council' in t or p['title'].lower().startswith('as seen on forbes'):
        return 'Forbes Q&A'
    if t & AI: return 'AI'
    if t & CRYPTO: return 'Crypto & Digital Money'
    if t & STATES: return 'States & Munis'
    return 'Fed & Economy'

# ---- files ----
def zread(path):
    path = urllib.parse.unquote(path)
    for cand in (path, re.sub(r'^images/size/w\d+/', 'images/', path)):
        if 'content/' + cand in znames:
            return cand, z.read('content/' + cand)
    return None, None

saved = {}
def save_asset(ghost_path):
    """ghost_path like 'images/2021/07/x.jpg' -> site path 'assets/articles/2021/07/x.jpg'"""
    ghost_path = re.sub(r'^images/size/w\d+/', 'images/', urllib.parse.unquote(ghost_path))
    if ghost_path in saved: return saved[ghost_path]
    real, raw = zread(ghost_path)
    if raw is None:
        print('  MISSING', ghost_path); saved[ghost_path] = None; return None
    kind, rest = real.split('/', 1)
    if kind == 'files':
        rel = 'assets/files/' + os.path.basename(rest).lower().replace('---', '-')
    elif kind == 'media':
        rel = 'assets/articles/media/' + rest
    else:
        rel = 'assets/articles/' + rest
    out = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    if kind == 'images' and rel.lower().endswith(('.jpg', '.jpeg', '.png', '.webp')):
        im = Image.open(io.BytesIO(raw))
        if im.width > 1400:
            im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
        if rel.lower().endswith('.png'):
            im.save(out, optimize=True)
        else:
            im.convert('RGB').save(out, quality=82, optimize=True, progressive=True)
    else:
        open(out, 'wb').write(raw)
    saved[ghost_path] = rel
    return rel

def thumb(rel, slug):
    """640x400 crop for list rows and cards."""
    if not rel: return None
    src = os.path.join(ROOT, rel)
    im = Image.open(src).convert('RGB')
    tw, th = 640, 400
    s = max(tw / im.width, th / im.height)
    im = im.resize((max(tw, round(im.width * s)), max(th, round(im.height * s))), Image.LANCZOS)
    l, t = (im.width - tw) // 2, (im.height - th) // 2
    out_rel = f'assets/articles/thumbs/{slug}.jpg'
    os.makedirs(os.path.join(ROOT, 'assets/articles/thumbs'), exist_ok=True)
    im.crop((l, t, l + tw, t + th)).save(os.path.join(ROOT, out_rel), quality=80, optimize=True, progressive=True)
    return out_rel

# ---- links to old Ghost pages ----
PAGE_MAP = {'about': 'about/', 'founder': 'about/', 'books': 'books/', 'contact': 'contact/',
            'privacy': 'privacy/', 'invite-dr-fischer-to-speak': 'speaking/',
            'products-services': 'about/#consulting'}

def map_internal(url):
    """Return the new site-relative path for an old eBooleant URL, or None if it is external."""
    u = url.replace('__GHOST_URL__', 'https://www.ebooleant.com')
    m = re.match(r'https?://(www\.)?ebooleant\.com(/[^?#]*)?([?#].*)?$', u)
    if not m: return None
    path, frag = (m.group(2) or '/'), (m.group(3) or '')
    if frag.startswith('#/portal'): return '#signup'
    if path.startswith('/content/'):
        rel = save_asset(path[len('/content/'):])
        return '{ROOT}' + rel if rel else None
    parts = [x for x in path.split('/') if x]
    if not parts: return '{ROOT}'
    last = parts[-1]
    if last in slugs: return '{ROOT}articles/' + last + '/'
    if last in PAGE_MAP: return '{ROOT}' + PAGE_MAP[last]
    for s in slugs:                       # old /blog/2020/05-26/a-quick-take-... style links
        if s.startswith(last[:25]) or last.startswith(s[:25]): return '{ROOT}articles/' + s + '/'
    print('  unmapped internal link:', url); return '{ROOT}'

def clean(body):
    body = re.sub(r'<style.*?</style>', '', body, flags=re.S)
    # Ghost's own signup boxes: the site has its own on every page
    body = re.sub(r'<div class="kg-card kg-signup-card.*?</form>\s*</div>\s*</div>\s*</div>', '', body, flags=re.S)
    body = re.sub(r'<div class="kg-card kg-signup-card.*?</div>\s*</div>', '', body, flags=re.S)
    # Ghost video player -> plain HTML video
    def vid(m):
        f = m.group(0)
        src = re.search(r'<video[^>]*src="([^"]+)"', f).group(1)
        poster = re.search(r"url\('([^']+)'\)", f)
        cap = re.search(r'<figcaption>(.*?)</figcaption>', f, re.S)
        ps = f' poster="{poster.group(1)}"' if poster else ''
        c = f'<figcaption>{cap.group(1)}</figcaption>' if cap else ''
        return f'<figure class="kg-card kg-video-card"><video src="{src}"{ps} controls muted loop playsinline preload="metadata"></video>{c}</figure>'
    body = re.sub(r'<figure class="kg-card kg-video-card.*?</figure>', vid, body, flags=re.S)
    body = re.sub(r'\s(srcset|sizes)="[^"]*"', '', body)
    # survey link was cut in the plan: keep the words, drop the link
    body = re.sub(r'<a [^>]*href="https://surveys\.userleap\.io[^"]*"[^>]*>(.*?)</a>', r'\1', body, flags=re.S)
    def attr(m):
        name, url = m.group(1), m.group(2)
        new = map_internal(url)
        return f'{name}="{new}"' if new is not None else m.group(0)
    body = re.sub(r'\b(src|href|poster)="([^"]+)"', attr, body)
    body = re.sub(r"url\('([^']+)'\)", lambda m: "url('" + (map_internal(m.group(1)) or m.group(1)) + "')", body)
    # "Sign up" / "Subscribe" buttons point at the site's own signup box
    body = re.sub(r'(<a href=")\{ROOT\}(" class="kg-btn)', r'\1#signup\2', body)
    return body

def excerpt(p):
    if p.get('custom_excerpt'): return p['custom_excerpt'].strip()
    t = re.sub(r'\s+', ' ', p.get('plaintext') or '').strip()
    if len(t) <= 190: return t
    cut = t[:190].rsplit(' ', 1)[0].rstrip(',;:—–-')
    return cut + '…'

arts = []
for p in pub:
    print(p['slug'])
    feat = None
    if p['feature_image']:
        feat = map_internal(p['feature_image'])
        feat = feat.replace('{ROOT}', '') if feat else None
    body = clean(p['html'] or '')
    words = len(re.findall(r'\w+', p.get('plaintext') or ''))
    arts.append({
        'slug': p['slug'], 'title': p['title'], 'date': p['published_at'][:10],
        'topic': topic(p), 'tags': post_tags.get(p['id'], []),
        'excerpt': excerpt(p), 'minutes': max(1, round(words / 230)),
        'image': feat, 'image_alt': p.get('feature_image_alt') or '',
        'image_caption': p.get('feature_image_caption') or '',
        'thumb': thumb(feat, p['slug']), 'html': body,
    })

privacy = [x for x in data['posts'] if x['slug'] == 'privacy'][0]['html']
brochure = save_asset('files/2026/07/eBooleant-AI-Brochure---Digital.pdf')
json.dump({'articles': arts, 'privacy_html': privacy, 'brochure': brochure},
          open(os.path.join(ROOT, '_tools', 'articles.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
print('done:', len(arts), 'articles;', sum(1 for v in saved.values() if v), 'files saved')
