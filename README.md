# Satya Maddipati’s portfolio

Static HTML, one stylesheet, and vanilla JavaScript, published by GitHub Pages
from the root of `master`. No framework, webfonts, analytics or third-party requests.

## Layout

| Path | What it is |
|---|---|
| `src/pages/**/*.html` | **Edit these.** Page bodies with a JSON front-matter comment. |
| `src/featured.html` | Shared project cards for the home and projects pages. The builder resolves `{{search_repo}}` to Satya’s fork. |
| `scripts/build_site.py` | Wraps each page in the shared head, header and footer; writes the routes and `sitemap.xml`. Standard library only. |
| `index.html`, `about/`, `research/`, `projects/*/`, `resume/`, `blog/`, `404.html` | Generated output, committed because Pages serves it directly. Do not edit by hand. |
| `assets/css/site.css` | The only stylesheet loaded by the site. |
| `assets/js/site.js` | Mobile menu, theme preference, copyright year, city clocks and photo viewer. Navigation and photo links work without JS. |
| `resume/content.json` | Data for the web résumé at `/resume/`. |
| `resume/source/*.tex` | Sources for `resume/resume.pdf` (ML/AI, the default) and `resume/resume-swe.pdf`. |
| `assets/images/og-card.png` | Social card, regenerated with `scripts/make_og_image.py` (needs Pillow). |

The homepage uses a compact version of the shared project cards. The gallery loads
560px previews and links to full-size originals. Clocks use browser time and IANA
time zones. The theme follows the system until a visitor picks a theme, which is
stored locally under `portfolio-theme`.

## Edit, build, check

```sh
python3 scripts/build_site.py                 # after editing src/pages or resume/content.json
python3 scripts/check_site.py                 # structure, deployed references, metadata, contrast
node --check assets/js/site.js
node --test scripts/check_behavior.cjs        # menu logic
python3 -m http.server 8000 --bind 127.0.0.1 &
PLAYWRIGHT_MODULE=/path/to/node_modules/playwright node scripts/check_browser.cjs
```

`check_site.py` fails if generated pages are stale, or if a page references a file
that exists locally but would not be published. That second check exists because
production once referenced `/assets/js/site.js` while the repository only tracked
`/script.js`, and the old checks passed.

To rebuild the résumé PDFs after editing a source:

```sh
pdflatex -output-directory=/tmp resume/source/resume_ml.tex  && cp /tmp/resume_ml.pdf  resume/resume.pdf
pdflatex -output-directory=/tmp resume/source/resume_swe.tex && cp /tmp/resume_swe.pdf resume/resume-swe.pdf
```

Keep `resume/content.json` in step with the PDFs.

## Content rules

Every number on the site names the system it came from. Employer work is described
without code, data or internal diagrams. Team and AI-assisted projects say so.

## Maintaining the showcase

The GitHub section uses direct links to profiles, code and history. No API requests or credentials are needed. Keep the personal fork and upstream authorship separate. Update the research page, featured cards and résumé sources together when results change. The December 2026 study reports one supervised run. RLOO is an unevaluated extension.

## November 2026 rebuild: what changed

- **Fixed** the missing-script reference and the checks that failed to catch it.
- **Repositioned** the homepage: role, affiliation and evidence in the first screen;
  an impact strip; four featured case studies; experience, skills, education; a
  contact block on every page.
- **Added** case studies for the Tata AIA systems, the course Q&A RAG pipeline and
  Buzzer; a projects index; a 404 page; a second résumé PDF; a social card;
  breadcrumbs and structured data.
- **Rewrote** the research page for the current distillation project and the
  Reason-Guessr page to match its published report.
- **Removed** unsupported metrics, placeholder notes, the empty “life, lately”
  section, AI-generated lifestyle photos, Twitter links, and two redundant
  stylesheets. `scripts/build_resume.py` was folded into `build_site.py`.
- **Consolidated** three stylesheets into one and seven hand-copied layouts into one.

## Dormant and leftover files

- `assets/js/live/`, `assets/data/`, `assets/css/lately.css`, `scripts/check_lately.cjs`,
  `docs/DATA_INTEGRATIONS.md`: the “life, lately” feature. Not rendered. The markup
  is saved in `docs/snippets/life-lately.html` if you want it back.
- `profile.jpg`, `assets/projects/*.svg` and several images in
  `assets/images/` are no longer referenced. They are still published because Pages
  serves the whole tree; delete them when you are sure.
- `docs/PRECOMMIT_QA.md` describes the September state of the site.
