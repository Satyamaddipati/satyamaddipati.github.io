"""Static checks on the files GitHub Pages actually serves.

    python3 scripts/check_site.py

Covers: build output is current; HTML structure; every local href/src resolves
to a file tracked for deployment (not merely present on disk); fragments and
IDs; head metadata; heading order; image attributes; a shared header and
footer; sitemap and robots; text-palette contrast read from site.css.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://satyamaddipati.github.io'
VOID = {'meta', 'link', 'img', 'br', 'hr', 'input', 'source', 'wbr', 'area', 'base', 'embed', 'param', 'track'}
SKIP_DIRS = {'src', 'docs', 'output', 'node_modules', '.git'}
errors = []


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.stack, self.errors = [], [], [], []
        self.headings, self.meta, self.links = [], {}, {}
        self.title, self.in_title, self.main, self.lang = '', False, 0, None
        self.header_html, self.footer_html, self.capture, self.capture_depth = [], [], None, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if self.capture is None and tag in ('header', 'footer') and a.get('class', '').startswith('site-'):
            self.capture, self.capture_depth = tag, len(self.stack)
        if self.capture:
            cleaned = [(k, v) for k, v in attrs if k != 'aria-current']
            (self.header_html if self.capture == 'header' else self.footer_html).append((tag, tuple(cleaned)))
        if tag == 'html':
            self.lang = a.get('lang')
        if 'id' in a:
            self.ids.append(a['id'])
        for key in ('href', 'src'):
            if key in a and not (tag == 'link' and a.get('rel') == 'canonical'):
                self.refs.append(a[key])
        if tag == 'meta':
            name = a.get('name') or a.get('property')
            if name:
                self.meta[name] = a.get('content', '')
        if tag == 'link' and a.get('rel'):
            self.links[a['rel']] = a.get('href', '')
        if tag == 'img':
            if 'alt' not in a:
                self.errors.append(f'image missing alt: {a.get("src")}')
            if 'width' not in a or 'height' not in a:
                self.errors.append(f'image missing width/height (layout shift): {a.get("src")}')
        if tag == 'a' and a.get('target') == '_blank' and 'noopener' not in a.get('rel', ''):
            self.errors.append(f'target=_blank without rel=noopener: {a.get("href")}')
        if tag == 'a' and a.get('href', '').startswith('http://'):
            self.errors.append(f'insecure link: {a["href"]}')
        if re.fullmatch(r'h[1-6]', tag):
            self.headings.append(int(tag[1]))
        if tag == 'title':
            self.in_title = True
        if tag == 'main':
            self.main += 1
        if tag in ('a', 'button') and tag in self.stack:
            self.errors.append('nested ' + tag)
        if tag not in VOID:
            self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if not self.stack or self.stack[-1] != tag:
            self.errors.append('mismatched closing ' + tag)
        if tag in self.stack:
            self.stack = self.stack[:len(self.stack) - 1 - self.stack[::-1].index(tag)]
        if self.capture and len(self.stack) <= self.capture_depth:
            self.capture = None

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def deployed_files():
    """Files Git would publish: tracked plus untracked-but-not-ignored."""
    try:
        out = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '--cached', '--others', '--exclude-standard'],
                             capture_output=True, text=True, check=True).stdout.splitlines()
        return {ROOT / line for line in out if (ROOT / line).exists()}
    except (OSError, subprocess.CalledProcessError):
        return None


# 1. Generated pages must match their sources.
build = subprocess.run([sys.executable, str(ROOT / 'scripts/build_site.py'), '--check'], capture_output=True, text=True)
if build.returncode:
    errors.append((build.stdout + build.stderr).strip())

html_files = [f for f in ROOT.rglob('*.html') if not (set(f.relative_to(ROOT).parts[:-1]) & SKIP_DIRS)]
pages = {}
for file in html_files:
    page = Page()
    page.feed(file.read_text())
    pages[file.resolve()] = page
published = deployed_files()

# 2. Per-page structure, metadata and references.
for file, page in pages.items():
    rel = str(file.relative_to(ROOT))
    errors.extend(f'{rel}: {e}' for e in page.errors)
    if page.stack:
        errors.append(f'{rel}: unclosed tags {page.stack}')
    dupes = {i for i in page.ids if page.ids.count(i) > 1}
    if dupes:
        errors.append(f'{rel}: duplicate ids {sorted(dupes)}')
    if page.headings.count(1) != 1 or page.main != 1:
        errors.append(f'{rel}: expected exactly one h1 and one main')
    for prev, cur in zip(page.headings, page.headings[1:]):
        if cur > prev + 1:
            errors.append(f'{rel}: heading level jumps from h{prev} to h{cur}')
    if page.lang != 'en':
        errors.append(f'{rel}: missing lang="en"')
    title, desc = page.title.strip(), page.meta.get('description', '')
    if not 15 <= len(title) <= 90:
        errors.append(f'{rel}: title length {len(title)} outside 15–90')
    if not 60 <= len(desc) <= 260:
        errors.append(f'{rel}: description length {len(desc)} outside 60–260')
    route = '/' + rel.replace('index.html', '')
    canonical = page.links.get('canonical')
    if rel != '404.html' and canonical != BASE + route:
        errors.append(f'{rel}: canonical {canonical} != {BASE + route}')
    for key in ('og:title', 'og:description', 'og:url', 'og:image', 'twitter:card', 'viewport'):
        if not page.meta.get(key):
            errors.append(f'{rel}: missing meta {key}')
    og = page.meta.get('og:image', '')
    if og.startswith(BASE) and not (ROOT / og[len(BASE):].lstrip('/')).is_file():
        errors.append(f'{rel}: og:image file missing: {og}')
    for ref in page.refs:
        url = urlsplit(ref)
        if url.scheme or url.netloc:
            continue
        target = ROOT / url.path.lstrip('/') if url.path.startswith('/') else file.parent / url.path if url.path else file
        if target.is_dir():
            target = target / 'index.html'
        if not target.exists():
            errors.append(f'{rel}: missing {ref}')
        elif published is not None and target.resolve() not in {p.resolve() for p in published}:
            errors.append(f'{rel}: {ref} exists locally but is git-ignored, so it will 404 when deployed')
        elif url.fragment and target.resolve() in pages and unquote(url.fragment) not in pages[target.resolve()].ids:
            errors.append(f'{rel}: missing anchor {ref}')

# 3. One header and footer everywhere.
reference = pages.get((ROOT / 'index.html').resolve())
if reference:
    for file, page in pages.items():
        if page.header_html != reference.header_html or page.footer_html != reference.footer_html:
            errors.append(f'{file.relative_to(ROOT)}: header or footer differs from index.html')

# 4. Titles and descriptions are unique; sitemap and robots agree with the pages.
for label, values in (('title', [p.title.strip() for p in pages.values()]),
                      ('description', [p.meta.get('description') for p in pages.values()])):
    if len(values) != len(set(values)):
        errors.append(f'duplicate page {label}s')
sitemap = (ROOT / 'sitemap.xml').read_text()
for loc in re.findall(r'<loc>(.*?)</loc>', sitemap):
    target = ROOT / loc[len(BASE):].lstrip('/') / 'index.html'
    if not loc.startswith(BASE) or not target.is_file():
        errors.append(f'sitemap.xml: no page for {loc}')
    elif pages[target.resolve()].meta.get('robots', '').startswith('noindex'):
        errors.append(f'sitemap.xml: lists noindex page {loc}')
if f'Sitemap: {BASE}/sitemap.xml' not in (ROOT / 'robots.txt').read_text():
    errors.append('robots.txt: missing Sitemap line')

# 5. Text contrast, read from the stylesheet so the check follows the real palette.
css = (ROOT / 'assets/css/site.css').read_text()


def luminance(color):
    channels = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    channels = [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in channels]
    return sum(c * w for c, w in zip(channels, (.2126, .7152, .0722)))


def contrast(a, b):
    light, dark = sorted((luminance(a), luminance(b)), reverse=True)
    return (light + .05) / (dark + .05)


pairs = [(fg, bg) for fg in ('ink', 'heading', 'muted', 'accent', 'accent-dark') for bg in ('paper', 'surface', 'tint')]
pairs += [(fg, bg) for fg in ('uw-madison', 'iit-bombay') for bg in ('paper', 'surface')]
pairs += [('surface', 'accent'), ('surface', 'accent-dark'), ('paper', 'heading')]
for selector in (':root', ':root[data-theme="dark"]'):
    rule = re.search(re.escape(selector) + r'\s*\{([^}]*)\}', css)
    if not rule:
        errors.append(f'site.css: missing palette {selector}')
        continue
    tokens = dict(re.findall(r'--([a-z-]+):\s*#([0-9A-Fa-f]{6})\b', rule.group(1)))
    worst = None
    for fg, bg in pairs:
        if fg not in tokens or bg not in tokens:
            errors.append(f'site.css: missing color token --{fg} or --{bg}')
            continue
        ratio = contrast(tokens[fg], tokens[bg])
        if worst is None or ratio < worst[0]:
            worst = (ratio, fg, bg)
        if ratio < 4.5:
            errors.append(f'{selector} contrast --{fg} on --{bg} is {ratio:.2f}:1 (needs 4.5:1)')
    if worst:
        print(f'{selector} lowest text contrast: {worst[0]:.2f}:1 (--{worst[1]} on --{worst[2]})')

if errors:
    raise SystemExit('FAIL\n' + '\n'.join(errors))
print(f'PASS: {len(pages)} pages. Build current; structure, deployed references, anchors, metadata, '
      'headings, images, shared header/footer, sitemap, robots, contrast.')
