"""Build the static site from src/pages into the routes GitHub Pages serves.

Standard library only. Every page shares one layout (head metadata, header,
footer), so navigation, canonical URLs and social tags cannot drift apart.

    python3 scripts/build_site.py           # write the pages and sitemap.xml
    python3 scripts/build_site.py --check   # exit 1 if committed output is stale

Each file in src/pages starts with a JSON front-matter comment:

    <!--meta {"path": "/about/", "title": "...", "description": "..."} -->

Optional keys: nav (projects|research|about), noindex, og_type, css
(extra stylesheets), body_class, jsonld (extra schema.org object).
The résumé page uses {{resume}}, rendered from resume/content.json.
"""
from html import escape
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / 'src' / 'pages'
BASE = 'https://satyamaddipati.github.io'
NAME = 'Satya Bhargav Maddipati'
EMAIL = 'sbmaddipati@wisc.edu'
GITHUB = 'https://github.com/Satyamaddipati'
SEARCH_REPO = GITHUB + '/deep-search-agents'
LINKEDIN = 'https://www.linkedin.com/in/satya-bhargav-maddipati-9a47b8158/'
RESUME_PDF = '/resume/resume.pdf'
OG_IMAGE = '/assets/images/og-card.png'
NAV = [('projects', '/projects/', 'Projects'), ('research', '/research/', 'Research'),
       ('experience', '/#experience', 'Experience'), ('about', '/about/', 'About')]
RESUME_LINK = f'<a href="{RESUME_PDF}" download="Satya-Maddipati-Resume.pdf">Resume <span aria-hidden="true">↓</span></a>'

PERSON = {
    '@context': 'https://schema.org', '@type': 'Person', 'name': NAME,
    'alternateName': 'Satya Maddipati', 'url': BASE + '/', 'email': 'mailto:' + EMAIL,
    'image': BASE + '/assets/images/satya-maddipati-480.jpg',
    'jobTitle': 'Backend & AI Systems Engineer',
    'description': 'Backend software engineer who builds production AI systems; M.S. Computer Sciences student at UW–Madison. '
                   'Previously shipped production LLM, RAG and agentic systems at Tata AIA Life Insurance.',
    'affiliation': {'@type': 'CollegeOrUniversity', 'name': 'University of Wisconsin–Madison'},
    'alumniOf': [{'@type': 'CollegeOrUniversity', 'name': 'Indian Institute of Technology Bombay'}],
    'knowsAbout': ['Backend engineering', 'FastAPI', 'Kubernetes', 'Machine learning', 'Large language models', 'Retrieval-augmented generation',
                   'Model evaluation', 'Knowledge distillation', 'PyTorch', 'Python'],
    'sameAs': [GITHUB, LINKEDIN],
}


def external(url, label):
    return f'<a href="{url}" rel="noopener">{label}</a>'


def header(nav):
    current = ' aria-current="page"'
    links = ''.join(
        f'<a href="{href}"{current if key == nav else ""}>{label}</a>'
        for key, href, label in NAV) + RESUME_LINK
    return f'''  <a class="skip-link" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="wordmark" href="/" aria-label="Satya Maddipati home">SM<span>.</span></a>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav" hidden>Menu</button>
      <nav id="main-nav" class="site-nav" aria-label="Main">{links}<a class="nav-cta" href="#contact">Contact</a></nav>
      <button type="button" id="theme-toggle" hidden aria-label="Switch to dark mode">
        <svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <path class="moon" d="M21 13A9 9 0 1 1 11 3a7 7 0 0 0 10 10Z"/>
          <g class="sun"><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5"/></g>
        </svg>
      </button>
    </div>
  </header>'''


FOOTER = f'''  <footer id="contact" class="site-footer" tabindex="-1">
    <div class="wrap">
      <section class="contact" aria-labelledby="contact-title">
        <h2 id="contact-title">Contact</h2>
        <div class="contact-actions">
          <a class="button button-solid" href="mailto:{EMAIL}">{EMAIL}</a>
        </div>
        <ul class="contact-links">
          <li>{external(GITHUB, 'GitHub')}</li>
          <li>{external(LINKEDIN, 'LinkedIn')}</li>
          <li><a href="/resume/">Web resume</a></li>
          <li><a href="/blog/">Notes</a></li>
        </ul>
      </section>
      <details class="credits"><summary>Image credits</summary>
        <p>Bascom Hall by <a href="https://commons.wikimedia.org/wiki/File:Bascom_Hall_on_the_UW_Madison_campus_in_Madison,_WI_(6351014921).jpg">Richard Hurd</a>, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>. IIT Bombay main building by <a href="https://commons.wikimedia.org/wiki/File:Main_building_in_IIT_Bombay.jpg">Shishirdasika</a>, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>; both resized and cropped, and the IIT Bombay adaptation remains CC BY-SA 4.0. Portrait and Lake Mendota sunset by Satya Maddipati. <a href="/assets/IMAGE_CREDITS.md">Full image credits</a>.</p>
      </details>
      <div class="footer-bottom"><span>© <span id="year">2026</span> {NAME}</span><span>Static HTML and CSS, no trackers.</span></div>
    </div>
  </footer>'''


def render_resume():
    data = json.loads((ROOT / 'resume/content.json').read_text())

    schools = {
        'University of Wisconsin–Madison': 'uw-madison',
        'Indian Institute of Technology Bombay': 'iit-bombay',
        'IIT Bombay': 'iit-bombay',
    }

    def item(entry):
        heading = entry.get('organization') or entry['title']
        school = schools.get(heading)
        attr = f' class="{school}"' if school else ''
        out = ['<article class="resume-item"><div class="resume-item-heading">',
               f'<h4{attr}>{escape(heading)}</h4>']
        if entry.get('dates'):
            out.append(f'<span>{escape(entry["dates"])}</span>')
        out.append('</div>')
        if entry.get('organization'):
            role = escape(entry['title'])
            if entry.get('location'):
                role += f' · {escape(entry["location"])}'
            out.append(f'<p><strong>{role}</strong></p>')
        if entry.get('tech'):
            out.append(f'<p class="resume-tech">{escape(entry["tech"])}</p>')
        for key in ('details', 'description'):
            if entry.get(key):
                out.append(f'<p>{escape(entry[key])}</p>')
        if entry.get('bullets'):
            out.append('<ul>' + ''.join(f'<li>{escape(b)}</li>' for b in entry['bullets']) + '</ul>')
        if entry.get('url'):
            out.append(f'<p><a href="{escape(entry["url"], quote=True)}">{escape(entry.get("url_label", "Details"))}</a></p>')
        out.append('</article>')
        return '\n'.join(out)

    out = [f'<h2 class="resume-name">{escape(data["name"])}</h2>',
           f'<p class="resume-summary">{escape(data["summary"])}</p>',
           '<ul class="resume-contact">',
           f'<li>{escape(data["location"])}</li>',
           f'<li><a href="mailto:{escape(data["email"])}">{escape(data["email"])}</a></li>',
           f'<li>{external(escape(data["github"], quote=True), "GitHub")}</li>',
           f'<li>{external(escape(data["linkedin"], quote=True), "LinkedIn")}</li>',
           '</ul>']
    for title, key in [('Education', 'education'), ('Experience', 'experience'),
                       ('Research and projects', 'projects')]:
        out.append(f'<section class="resume-section"><h3>{title}</h3>')
        out.extend(item(entry) for entry in data[key])
        out.append('</section>')
    out.append('<section class="resume-section resume-skills"><h3>Technical skills</h3>')
    out.extend(f'<p><strong>{escape(k)}:</strong> {escape(v)}</p>' for k, v in data['skills'].items())
    out.append('</section>')
    out.append('<section class="resume-section"><h3>Leadership and honors</h3><article class="resume-item"><ul>')
    out.extend(f'<li>{escape(h)}</li>' for h in data['honors'])
    out.append('</ul></article></section>')
    return '\n'.join(out)


def breadcrumbs(path, title):
    parts = [('Home', '/')]
    if path.startswith('/projects/') and path != '/projects/':
        parts.append(('Projects', '/projects/'))
    parts.append((title, path))
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': name, 'item': BASE + href}
        for i, (name, href) in enumerate(parts)]}


def render(meta, body):
    path = meta['path']
    url = BASE + path
    title = escape(meta['title'])
    desc = escape(meta['description'], quote=True)
    robots = '\n  <meta name="robots" content="noindex">' if meta.get('noindex') else ''
    css = ''.join(f'\n  <link rel="stylesheet" href="{href}">' for href in meta.get('css', []))
    schemas = []
    if path == '/':
        schemas += [PERSON, {'@context': 'https://schema.org', '@type': 'WebSite', 'name': 'Satya Maddipati', 'url': BASE + '/'}]
    elif not meta.get('noindex'):
        schemas.append(breadcrumbs(path, meta.get('short_title', meta['title'].split(' | ')[0])))
    if meta.get('jsonld'):
        extra = dict(meta['jsonld'])
        extra.setdefault('@context', 'https://schema.org')
        extra.setdefault('author', {'@type': 'Person', 'name': NAME, 'url': BASE + '/'})
        extra.setdefault('url', url)
        schemas.append(extra)
    jsonld = ''.join(
        '\n  <script type="application/ld+json">' + json.dumps(s, ensure_ascii=False, separators=(',', ':')) + '</script>'
        for s in schemas)
    if '{{featured' in body:
        featured = (SRC.parent / 'featured.html').read_text().strip()
        body = body.replace('{{featured}}', featured)
        # The homepage keeps its project list short; research cards appear in its Research section.
        body = body.replace('{{featured_home}}', re.sub(
            r'\n  <article class="card showcase" data-home="no">.*?</article>', '', featured, flags=re.S))
    body = body.replace('{{search_repo}}', SEARCH_REPO)
    if '{{resume}}' in body:
        body = body.replace('{{resume}}', render_resume())
    body_class = f' class="{meta["body_class"]}"' if meta.get('body_class') else ''
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
  <meta name="author" content="{NAME}">{robots}
  <meta name="theme-color" content="#FAF8F3">
  <script>
    document.documentElement.classList.add('js');
    try {{
      const theme = localStorage.getItem('portfolio-theme');
      if (theme === 'dark' || (!theme && matchMedia('(prefers-color-scheme: dark)').matches))
        document.documentElement.dataset.theme = 'dark';
    }} catch {{}}
  </script>
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{meta.get('og_type', 'website')}">
  <meta property="og:site_name" content="Satya Maddipati">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}{OG_IMAGE}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="Satya Bhargav Maddipati — backend and AI systems engineer; M.S. Computer Sciences, UW–Madison">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/assets/css/site.css">{css}
  <script src="/assets/js/site.js" defer></script>{jsonld}
</head>
<body{body_class}>
{header(meta.get('nav'))}
{body.strip()}
{FOOTER}
</body>
</html>
'''


def load_pages():
    pages = []
    for file in sorted(SRC.rglob('*.html')):
        text = file.read_text()
        match = re.match(r'<!--meta\s*(\{.*?\})\s*-->\n?', text, re.S)
        if not match:
            raise SystemExit(f'{file.relative_to(ROOT)}: missing <!--meta {{...}} --> front matter')
        meta = json.loads(match.group(1))
        pages.append((meta, text[match.end():], file))
    return pages


def outputs():
    pages = load_pages()
    result = {}
    for meta, body, _ in pages:
        path = meta['path']
        target = ROOT / '404.html' if path == '/404.html' else ROOT / path.strip('/') / 'index.html'
        result[target] = render(meta, body)
    locs = sorted((m['path'] for m, _, _ in pages if not m.get('noindex')), key=lambda p: (p.count('/'), p))
    result[ROOT / 'sitemap.xml'] = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{BASE}{loc}</loc></url>\n' for loc in locs) + '</urlset>\n')
    return result


def main():
    check = '--check' in sys.argv
    stale = []
    for target, text in outputs().items():
        current = target.read_text() if target.exists() else None
        if current == text:
            continue
        if check:
            stale.append(str(target.relative_to(ROOT)))
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text)
            print('wrote', target.relative_to(ROOT))
    if stale:
        raise SystemExit('Stale build output (run python3 scripts/build_site.py): ' + ', '.join(stale))
    print('Build output is current.' if check else 'Build complete.')


if __name__ == '__main__':
    main()
