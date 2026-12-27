# Pinned repositories

Audit of github.com/Satyamaddipati (public repos, checked 2026-12-25):

- **Own, with code:** `deep-search-agents` (renamed from `deepserachagents`), `silentcommand`, `codepath-applied-ai-project`.
- **Own, but listed as a fork:** `satyamaddipati.github.io` is a fork of `mmistakes/minimal-mistakes`. The fork note, the description "Jekyll theme for building a personal site," and the theme's homepage link all show on the repo. The site is now entirely your own code.
- **Empty:** `Spendly` has no commits. Don't pin it. Delete it or push the code.
- **Forks not worth pinning:**
  - `geoguessr-bot` has 0 commits beyond `khyathi-vag/geoguessr-bot`, and you aren't listed as a contributor there.
  - `tapnet`, `ai110-module4…` and `ai110-module5…` have 0 commits of your own.
  - The other `ai110-*` forks are course starters with 1–13 commits each.
- **Your forks with real work:** `ai201-project1-unofficial-guide-starter-v2026` has 16 commits of yours, and `Fitfindr-starter-v2026` has 5.
- **Private code:** Buzzer and Course Q&A have none public, so they can't be pinned. The profile README links their write-ups instead.

## Order

| # | Repo | Why it's here |
| --- | --- | --- |
| 1 | `deep-search-agents` | Research code: LLM agents, vLLM, SFT, one A100 |
| 2 | `bug-hunter-agent` | Agent with tool calls and a critic (AI engineering) |
| 3 | `silentcommand` | Swift macOS app, on-device signal classification, evaluation |
| 4 | `satyamaddipati.github.io` | Custom static-site generator with Python build and Node/Playwright tests |
| 5 | `campus-guide-rag` *(fork)* | RAG with a chunking study and refusal on missing evidence |
| 6 | `fitfindr-agent` *(fork)* | Tool-using planning agent with an explicit empty-result branch |

Slots 5 and 6 are course-starter forks with your work on top. Pin them only after:

- removing the course's instruction blocks from their READMEs (they still contain grading notes such as "This file is your submission"), and
- renaming them.

Until then, pinning four repos is fine. When Buzzer, Course Q&A or the flagship project goes public, it should replace slot 5 or 6. <!-- TODO(satya): can the Buzzer or Course Q&A code be made public under the course's rules? -->

The four renames are optional except the first. GitHub redirects old URLs, but tell me when one is done and I'll update the links on the site and résumé.

## Description and topics for each

Paste the description into **About → ⚙︎ → Description** and the topics into **Topics**. Set **Website** where one is given.

### 1. `deep-search-agents` (renamed)
- **Description:** Training a Qwen3-8B search agent on one-turn corrections from a Qwen3-32B teacher; evaluated offline on BrowseComp-Plus. CS 769 team project.
- **Website:** `https://satyamaddipati.github.io/research/`
- **Topics:** `llm-agents` `search-agents` `distillation` `supervised-fine-tuning` `vllm` `qwen3` `pytorch` `browsecomp-plus` `nlp-research`
- **README:** Add a "My role" line near the top: "Research framing, related work and qualitative evaluation. Team of two: my co-author built the pipeline and ran training." The current README doesn't say who did what.

### 2. `codepath-applied-ai-project` → suggested rename `bug-hunter-agent`
- **Description:** Agent that investigates buggy Python code, verifies each hypothesis with tool calls, and has a critic review the bug report. CodePath AI110 project.
- **Topics:** `ai-agents` `llm` `tool-use` `python` `debugging` `pytest` `streamlit`
- **Site note:** If you rename it, the homepage GitHub section links the old URL. I'll update it.

### 3. `silentcommand`
- **Description:** macOS prototype that recognizes a small set of silently mouthed phrases from AirPods motion data, using dynamic time warping, with an evaluation against ordinary head movement.
- **Topics:** `swift` `macos` `airpods` `motion-sensing` `dynamic-time-warping` `gesture-recognition` `on-device-ml`
- **Note:** The README title is "Silent Dictation" but the repo is `silentcommand`. Pick one name. <!-- TODO(satya): which name? -->

### 4. `satyamaddipati.github.io`
- **Description:** My portfolio: a dependency-free Python static-site build with link, accessibility and browser checks (Node + Playwright).
- **Website:** `https://satyamaddipati.github.io/`
- **Topics:** `portfolio` `static-site-generator` `python` `playwright` `github-pages` `accessibility`
- **Detach the fork:** Settings → General → Danger Zone → **Leave fork network**. If your account doesn't show that option, ask GitHub Support to detach it ("Detach fork" request). This also removes the Jekyll theme's description and homepage link, which you should then overwrite with the values above.

### 5. `ai201-project1-unofficial-guide-starter-v2026` → suggested rename `campus-guide-rag` (fork)
- **Description:** Retrieval-augmented Q&A over 88 campus-life posts: paragraph-packed chunks, cited sources, and a refusal when the corpus has no answer. CodePath AI201 project.
- **Topics:** `rag` `retrieval` `chunking` `llm` `python` `question-answering`

### 6. `Fitfindr-starter-v2026` → suggested rename `fitfindr-agent` (fork)
- **Description:** Planning agent that turns one shopping request into a listing search, an outfit suggestion and a caption, and stops with advice when nothing matches. CodePath AI201 project.
- **Topics:** `ai-agents` `tool-use` `llm` `python` `planning`

## Clean-up (optional)

- **Unchanged forks:** archive or delete `tapnet`, `geoguessr-bot`, `ai110-module4tinker-docubot-starter` and `ai110-module5tinker-bughound-starter`. They hold none of your own commits.
  - Keep `geoguessr-bot` if you want a code link for Reason-Guessr. The site already links khyathi-vag's original instead.
- **`Spendly`:** delete it or push its code.
