# Portfolio audit — 2026-11-16

Baseline: `master` at `86991586` (what GitHub Pages serves; production `index.html`
was byte-identical to it) plus the uncommitted working tree. Scores are my
assessment as a reviewer, not user-testing data.

## How the site is deployed

- GitHub Pages serves the repository root of `master` (the default branch). There is
  no workflow; `.nojekyll` means every file in the tree is published as-is.
- Work for this pass is on branch `portfolio/recruiter-ready`, uncommitted. Nothing
  was pushed or deployed.

## P0 — broken or damaging to credibility

| # | Finding | Evidence | Status |
|---|---|---|---|
| 1 | **Production loads a script that does not exist.** Every page references `/assets/js/site.js`; `master` only has `/script.js`. | `curl` → 404 for `/assets/js/site.js`, 200 for `/script.js`. | Fixed in the working tree (file exists, untracked). **Still broken in production until this branch is committed and deployed.** |
| 2 | Consequence of 1: no mobile menu toggle, stale copyright year. Navigation still worked because it is progressive enhancement. | Same. | Same. |
| 3 | **Checks validated a different file from the one deployed.** `check_behavior.cjs` on `master` reads root `script.js`; `check_site.py` only tests that a file exists on disk, so an untracked or ignored asset passes. | Both passed while production was broken. | Fixed: `check_site.py` now fails when a referenced file would not be published. |
| 4 | **Reason-Guessr was misdescribed.** The site said “predict where on Earth,” implied solo work, and called the link a live demo. The published report shows a three-person CS 766 project scoped to Croatia, and the site is a report, not an app. The CNN baseline also has a lower median error (82.8 km) than the headline 88.9 km. | reason-guessr.vercel.app | Rewritten with team, scope, full table and caveats. |
| 5 | **Unsupported headline metrics.** “50K+ evaluations/month · 89% correlation with human ratings” for the LLM evaluation platform appears in no current résumé, which says 1,000+ prompts. | Latest résumé source. | Removed. |
| 6 | **Research page described a superseded setup** (Qwen3-1.7B student, 4B teacher, MuSiQue). Current work is Qwen3-8B / Qwen3-32B on FRAMES. | Latest résumé; research repository config and history. | Rewritten. |
| 7 | **Dates and links disagree with the résumé.** Tata AIA ended “December 2025” (overlapping the M.S. start); LinkedIn pointed to `/in/sbmaddipati` while the résumé uses a different URL. | Résumé vs. HTML. | Aligned to the résumé; see CONTENT_VERIFICATION. |
| 8 | **The linked résumé PDF was six weeks stale** and did not match either current version. | PDF dated 2026-10-02. | Replaced with PDFs compiled from the supplied sources. |

## P1 — recruiter and content impact

- Hero said “Hello, I’m Satya. I build software and intelligent systems.” No role, no
  evidence, and half the first screen was a lake photograph.
- The strongest quantified work (Tata AIA) had no numbers on the homepage at all.
- The best-evidenced project (the course Q&A RAG system, with a real evaluation table)
  was not on the site. Buzzer and the distillation results were also missing.
- Only one of three project cards linked anywhere a reader could verify.
- Empty or placeholder sections were published: two “Exploring · no write-up yet”
  notes, an empty `/blog/`, and “life, lately” with “music integration coming soon.”
- Four lifestyle photos on About were AI-generated images shown beside personal text.
- No contact call to action beyond “Let’s grab coffee.”
- Open Graph image was a 854×1280 portrait or an SVG, which most platforms will not render.

## P2 — design, performance, maintainability

- Three stylesheets with conflicting rules; `site.css` carried roughly 200 lines for
  markup that no longer existed, and the homepage overrode the font and palette.
- Header, footer and head metadata were hand-copied into seven files.
- `theme-color` did not match the page background. Text as small as 8px on mobile.
- Structured data was a single `Person` with `jobTitle: Software Engineer` and a stale LinkedIn URL.
- Stale duplicates remain in the tree and are publicly served: `Resume.tex` (a
  JD-tailored variant), `profile.jpg`, several unused images. Left in place because
  they are your files; listed under follow-ups.

## P3 — optional

- The dormant “life, lately” modules, data files and `check_lately.cjs`.
- Dark mode. A custom domain. An analytics-free way to know whether the PDF is opened.

## Three reviewers, before and after

**Technical recruiter, 10 seconds.** Before: a name, “software and intelligent
systems,” a résumé button; no target role and no numbers. After: role, school, GPA,
graduation date, two years of production ML, five quantified results, and résumé,
GitHub, LinkedIn and email above the fold.

**ML hiring manager, 2 minutes.** Before: one case study with a 1.7 km improvement and
a research entry with “results not yet available.” After: four case studies with
architecture, evaluation method, results and failures; the Tata AIA work is clearly
labelled as unverifiable from outside.

**Senior engineer reading the implementation.** Before: a 404 on the only script,
tests that pass against the wrong file, dead CSS. After: one stylesheet, one layout,
a build that is checked for staleness, and browser tests at five widths.

| Dimension | Before | After | Basis |
|---|---|---|---|
| Positioning | 4 | 8 | Role and specialization stated; previously generic. |
| Credibility | 3 | 8 | Wrong or unsupported claims removed; limits stated. Capped by private code. |
| Engineering depth | 4 | 8 | Four real case studies with decisions and failures. |
| Project quality | 5 | 7 | Evidence is strong for two projects, résumé-only for others. |
| Design | 6 | 7 | Kept the paper and serif identity; denser, more consistent. |
| Navigation | 5 | 8 | Projects index, breadcrumbs, in-page contents, working mobile menu. |
| Recruiter usability | 4 | 8 | CTAs, two résumé versions, contact block on every page. |
| Accessibility | 6 | 8 | Contrast ≥ 5.2:1, focus outlines, heading order, 44px targets. Not screen-reader tested. |
| Content completeness | 4 | 7 | No placeholders. No public repositories or screenshots yet. |

## What was done

See the change summary in `README.md` and the fact-by-fact record in
`CONTENT_VERIFICATION.md`.

## Testing record

| Command | Result |
|---|---|
| `python3 scripts/build_site.py` | 12 pages and `sitemap.xml` written |
| `python3 scripts/check_site.py` | PASS, 12 pages; lowest text contrast 5.25:1 |
| `node --check assets/js/site.js` | OK |
| `node --test scripts/check_behavior.cjs` | 3 pass, 0 fail |
| `node scripts/check_browser.cjs` (Playwright 1.63, Chromium) | PASS: 12 routes × 375/390/768/1024/1440; no console errors, failed requests, overflow or broken images; mobile menu, Escape, focus return, skip link, focus outlines, 15 internal links, both PDFs, reduced motion, no-JS |
| `pdflatex` on both résumé sources | One page each, no errors |
| `git diff --check` | One pre-existing trailing space in `Resume.tex` (not touched) |
| `node --test scripts/check_lately.cjs` | Not run: targets the dormant section |
| Lighthouse | **Not measured.** Not installed; installing it needs a download I did not make. |
| Production | **Not verified.** Local preview only. Production still serves the old site. |

## Second review (same day)

- Research project re-scoped to what the artifacts support; see CONTENT_VERIFICATION.
- Featured order is now Tata AIA, RAG, research, Reason-Guessr: strongest evidence first.
- Two authentic screenshots added to the RAG case study.
- Mobile tables no longer clip their captions; team-voice wording fixed on Reason-Guessr.
- Reason-Guessr and GRPO/RLOO wording corrected in both résumé PDFs (each still one page).
- All checks rerun and passing; build is reproducible (`--check` clean after a rebuild);
  no referenced file is git-ignored; reference paths match on-disk case exactly.
- Lighthouse still not measured.

### Evidence you would need to supply

| For | What |
|---|---|
| Research page | Run logs or a results table with sample sizes; a sentence on what you personally built |
| Tata AIA | Nothing can be shown; a public talk, post or reference would help |
| Reason-Guessr | Permission to reuse report figures (cue-extraction example, Voronoi map); your individual role |
| Buzzer | A screenshot of the `point_click` results view from a running instance |
| Any project | A public repository, even a trimmed one |

## Next iteration

1. Publish code for at least one project (a cleaned copy of the RAG evaluation
   harness and results would be the most persuasive), then link it.
2. Add real screenshots: the Q&A board showing a cited AI answer; Buzzer’s
   `point_click` results view; Reason-Guessr cue output for one location.
3. Add error bars and the SFT/RL outcome to the research page when the runs finish.
4. Confirm the items in `CONTENT_VERIFICATION.md`, especially the LinkedIn URL and
   your individual contribution to Reason-Guessr.
5. Run Lighthouse against the deployed site and fix whatever it reports.
