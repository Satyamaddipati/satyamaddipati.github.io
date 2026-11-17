# Content verification — 2026-11-16

Source of truth, in order: the two résumé sources supplied on 2026-11-16
(`resume/source/`), then project repositories and published reports, then earlier
site content.

## Verified against an artifact

| Claim on the site | Evidence |
|---|---|
| Q&A RAG: architecture, 0.45 threshold and recall sweep, seven-row evaluation table, test counts (114 / 115 / 26), the failures quoted, deployment details | `qna-13` repository: `docs/sbmaddipati.md`, `eval/configs.json`, commit history (161 commits by you) |
| Q&A RAG: built with Claude Code; division of work with teammate | Your own individual document in that repository |
| Buzzer: stack, real-time path, `point_click` / `estimate`, image support, the two review-found bugs, CI gates, rejected alternatives | `buzzer-1` repository: `docs/realtime.md`, `docs/plans/t7-question-types.md`, `docs/sbmaddipati.md`, 41 non-log commits by you |
| Buzzer has no AI component | No model or embedding dependency in the backend |
| Q&A RAG screenshots (`assets/projects/course-qa-*.png`) | Cropped from `qna-13/docs/ui/after/`, committed by you; demo data only |
| Reason-Guessr: Croatia scope, three-person team, dataset, architecture, all table values, cue accuracies, prompt-collapse numbers | Published report at reason-guessr.vercel.app |
| Distillation: Qwen3-8B student, Qwen3-32B teacher, FRAMES, Serper/Jina tools, reverse-KL Drift-Onset formulas, judge schema ordering, verl training | Research repository source and configs |
| Production serves `master`; `site.js` 404 | `curl` against production on 2026-11-16 |
| Degrees, GPAs, dates, employers, titles, résumé bullets | Supplied résumé sources |

## Second review, 2026-11-16: research authorship and metrics

Evidence found for the search-agent project:

- A six-page ACL-format course proposal (CS 769), “Training Deep Search Agents
  through Teacher Steering,” with two authors. You are the second author.
- A one-page write-up of the Drift-Onset algorithm dated 2026-10-17 that carries
  only your collaborator’s name.
- A code repository in which all 31 commits are your collaborator’s. Your nine
  commits in the shared planning repository are automated checkpoints of the proposal.
- No result files. Nothing I can read supports 41%, 14 vs. 7, ~700 pairs or 100%.
- The RL code implements leave-one-out advantages without standard-deviation
  normalization, which is RLOO. GRPO appears only in the proposal’s objective.

What I changed because of it:

- **Site:** the research page states the course context, two authors, your author
  position, and who maintains the code. The 41% tile and the social-card tile were
  removed. It explains GRPO (proposal) vs. RLOO (code).
- **Résumé PDFs:** “GRPO” → “RLOO” in the ML résumé’s bullet and skills line.
- **Web résumé:** mirrors the PDF.

### Owner confirmation, 2026-11-16

You confirmed, as a project contributor, that you:

1. designed Drift-Onset;
2. built the distillation pipeline;
3. found and fixed the JSON schema-ordering bug.

Status: **owner-confirmed, not independently repository-verified.** The repository
shows that each thing exists and how it works; it does not show who did it, because
all commits are under your collaborator’s account. Commit authorship is not a
complete record of contribution (pair programming, shared machines, handoffs).

Wording, as you specified it:

| Where | Wording |
|---|---|
| ML résumé | “team of 2” in the project line; “Built a distillation pipeline”; “Designed Drift-Onset”; “Found and fixed a JSON schema-ordering bug in the LLM judge” |
| SWE résumé | “team of 2”; “Built a pipeline”; “Designed a single-pass reverse-KL rule (Drift-Onset)”; “Found and fixed a JSON schema-ordering bug in the LLM judge” |
| Research page | Two authors and your author position in the facts; a “My contributions” section naming the three items; a note that the repository history does not separate the two authors’ work |
| Homepage and projects cards | “Designed”, “Built”, “Found and fixed”, with “Two authors” |

Team context (“team of 2”, “two authors”) is stated wherever the claims appear.

### The JSON bug: what is and is not asserted

Asserted publicly: that you found and fixed a schema-ordering bug in the judge’s
JSON output; that the current schema orders `extracted_answer` and `reason` before
`correct` (verified in the code); and the general reason field order matters under
structured decoding with thinking disabled.

Removed as unverifiable: the specific symptom observed, the claim that the earlier
schema put `correct` first, and “false positives.” Add these back only in your own
words.

### The four research metrics: pending validation, not published

| Figure | Claim | Evidence |
|---|---|---|
| 41% | Failed FRAMES trajectories rescued by one teacher-rewritten turn | Pending |
| 14 vs. 7 | Rescues with Drift-Onset vs. max-divergence | Pending |
| ~700 | Outcome-validated steering pairs, from ~3K questions | Pending |
| 100% | Judge agreement with manual audit after the schema fix | Pending |

Removed on 2026-11-16 from both résumé PDFs, their LaTeX sources, the web résumé
and every site page. This file is the only place they remain. To restore one,
record the run identifier or log, the sample size and the date here first.

Reason-Guessr résumé lines were corrected in both PDFs: “self-built … deployed as a
live web app” became “team-built … Croatia dataset (team of 3)”; the SWE line no
longer says “interactive web app.”

## From the résumé only — please confirm

| Item | Why it needs your confirmation |
|---|---|
| Tata AIA figures: 50K+ users, 0.8 s p95, 99.5% uptime, 35%, 5+ models, +15%, 2M+ records | Internal, not checkable. Earlier notes also asked for metric definitions and windows. The site labels them as internal measurements. |
| “+15% classification accuracy” | Earlier site data said 78% → 94%, which is 16 points. The site now uses the résumé’s 15%. |
| Tata AIA dates and title: Jul 2023 – Aug 2025, Assistant Manager | Earlier site said Management Trainee until Jun 2024 and an end date of Dec 2025. The trainee period is no longer mentioned. |
| Your individual part of Reason-Guessr | The report credits three authors equally. The site attributes results to the team. |
| LinkedIn URL | Changed sitewide to the résumé’s `satya-bhargav-maddipati-9a47b8158`. The old `/in/sbmaddipati` may also be valid; LinkedIn blocks automated checks. |
| Location “Santa Clara, CA” | From the résumé; shown only on the web résumé. The site previously said Madison. |
| Multi-agent LLM evaluation platform; grounded vision-language agent; side-scroller | Résumé bullets only. Listed without case studies and marked “no public artifacts.” The evaluation platform was previously labelled Tata AIA work; the résumé lists it as a project, so the employer label was dropped. |
| AI Life Logger | No code available to me. Reduced to a project note that says its reliability properties are design goals. |
| “Looking for ML, AI, backend roles” and “M.S. expected May 2027” in the contact block and About | Taken from your brief and résumé. |

## Résumé wording you may want to revisit

Apart from the Reason-Guessr and GRPO/RLOO corrections described above, the PDFs are as you supplied them.

- Reason-Guessr still reports 88.9 km without the 82.8 km CNN baseline that the
  public report shows. The case study explains it; be ready to in an interview.
- The ML résumé source has a stray `SKILLS` comment above the last project. Harmless.

## Removed as unsupported or superseded

- “50K+ evaluations/month” and “89% correlation with human ratings.”
- “estimated 2,000+ person-hours annually.”
- Research setup with Qwen3-1.7B, a 4B teacher, MuSiQue and tool-call costs
  (kept as one sentence of history).
- “Where on Earth” framing and “Live demo” label for Reason-Guessr.
- PM2.5 RMSE values (0.44 at 1 day, 5.27 at 7 days): not in the current résumé, and
  the thesis is not in the repository. Restore them if you want; they were yours.
- Twitter/X links, the “Exploring” notes, KV-cache eviction aside, and the
  “Buzzer: AI-enabled / retrieval-based answer evaluation” idea from the brief.
- AI-generated lifestyle photographs from About (files are still in `assets/images/`).

## Deferred for lack of evidence

- Air-quality forecasting as a full case study: needs the thesis figures.
- Course Copilot (multi-agent study assistant with an MCP server, `course-copilot-37`):
  real and recent, but not on either résumé. A good fifth case study if you want it.
- Screenshots of any application, and any evaluation chart beyond the tables.

## Confidentiality and privacy

- No Tata AIA code, data, prompts or screenshots. Diagrams on that page are generic.
- Teammates and collaborators are not named on the site.
- The phone number appears only inside the résumé PDFs and their sources, as before.
- Course projects are described without linking private university repositories.
