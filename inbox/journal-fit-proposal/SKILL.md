---
name: journal-fit-proposal
description: Turn a finished manuscript into a concise, two-page, LaTeX/PDF journal-submission proposal — a fresh, verified ranking of 3 target journals with metrics and word limits, 3 verified references per journal, a short feasibility read (necessary focus, suggested contribution, reviewer pressure points), and a next-steps workplan. Black-and-white editorial design; neutral, impersonal voice; standardized author-date citations with clickable DOIs. Use when someone asks "where should this paper be published", for a submission-targeting brief, journal-fit analysis, or a where-to-publish report from an article (PDF/DOCX/text). Portable: uses only keyless public APIs (OpenAlex, Crossref).
---

# journal-fit-proposal

Produce a **two-page** publication-targeting brief for a finished article: three well-matched journals (verified metrics + word limits), three verified references per journal, a short feasibility read, and a next-steps workplan — in a **neutral, impersonal voice** (analysis of the paper and its path, never addressed to a reader or an "author"). A distinctive **black-and-white editorial design** (serif body, grotesque-sans labels, framed callout and feasibility boxes, a comparison table). The whole thing fits two pages; **page 1** carries the masthead, framing, callout, comparison table and the three journals, and **page 2** carries feasibility, the workplan, and the suggested bibliography.

Built to be a **model product**: every claim traces to a source, every journal metric is live-verified or flagged `[VERIFY]`, and every reference is checked against Crossref and rendered as a standardized citation with a clickable DOI. No number, DOI, or quartile is ever invented.

## Inputs
- The manuscript (PDF / DOCX / text). Extract its text first.
- Nothing else is required: the skill derives the field, topic, design, findings and candidate journals from the manuscript. Targeting defaults to **balanced** and the footer stamp to **Built with ARCHON** (neutral; no operator or author name needed). A targeting preference or a specific stamp may be supplied but are not required.

## Output
- `PROPOSAL_<name>.pdf` (+ `.tex`) — the two-page brief (page 1: masthead, framing, "bottom line" callout, at-a-glance table, three numbered journal entries; page 2: Focus & feasibility box, Workplan, Suggested bibliography).
- A targeting analysis (the full scored ranking) and the verified-citation set, as audit trail.

## Method (each phase closes on its own check; builder ≠ verifier)

**P0 — Freeze the SSOT.** Extract the paper's facts into one file: title, field/area, design, N, estimator, the headline findings (exact numbers), the stated contribution and limitations, and the journals its reference list already engages. *Gate:* a second pass (a different agent or a re-read) confirms each fact against the manuscript, verbatim; catch a planted wrong fact before trusting the gate. Zero checkable items = FAIL.

**P1 — Target journals (fresh, independent).** Build a candidate pool from the paper's field and the journals it already cites; do not privilege any journal because of a filename or a guess.
- Pull core metrics with `scripts/openalex_journals.py` (keyless OpenAlex).
- Verify the decision-grade facts from **authoritative pages**: Scopus CiteScore + SJR/Scimago quartile (note the *management-category* quartile, not just the best one), WoS index type (ESCI vs SSCI/SCIE), the **article word limit** from the official author guidelines, and OA/APC. Record a source URL for each. **Never bypass a bot-check / CAPTCHA**; read blocked pages in a real browser or use an authoritative alternative; unconfirmable → `[VERIFY]`, never a guess.
- Score **Fit / Reach / Realism** (1–5 each) and pick **3**. *Gate:* every metric sourced or `[VERIFY]`; a planted wrong metric must be caught.

**P2 — Bibliography (3 per journal, standardized + clickable).** For each chosen journal, select 3 recent, on-topic articles the paper should engage. Verify and render them with `scripts/verify_refs_full.py` (keyless Crossref: resolves each DOI, matches the title, and emits a ready **author-date citation** — full author list, "title", journal, volume/issue/pages — ending in `\doi{...}` so the DOI is a clickable link). *Gate:* every DOI PASS; a planted fabricated DOI must come back NOT_FOUND. Any fabrication blocks the list.

**P3 — Draft (neutral, two-page).** Fill `template.tex`. Keep it impersonal: **no "you", no "your", no "the author(s)", no "we"/"our"** — only the study, the paper, the work. Header = the paper **title at one uniform size** + field. Fill the three journal entries, the feasibility box, the workplan (edit the step-2 angles), and the suggested bibliography (paste the citations from P2). The template's `\newpage` keeps **all three journals on page 1**. *Gate:* every claim traces to the SSOT or the journal facts; neutrality holds; prose-guard clean (em-dash budget ≤ 1 in the prose; no antithesis foils, stress italics, or escalation).

**P4 — Render.** Compile to PDF (pdflatex/xelatex; run twice for the page-total footer) and check the **rendered pages** with `scripts/render_check.py`: exactly 2 pages, no leftover placeholders or `[VERIFY]`, references grouped by venue (never fused), the stamp present and centered, DOIs clickable, accents/symbols rendering (no tofu).

## Template
`template.tex` — a parameterized two-page layout (11pt, EB Garamond body, TeX Gyre Heros labels, A4, grayscale only) with `{{SLOTS}}` for the title, framing, callout, comparison table, three journal entries, feasibility, and the three grouped reference blocks. The footer carries the required stamp `{{STAMP}}`. The workplan is reusable (edit only the step-2 angles). See `example/` for a filled instance.

## BTVER/R self-test (ship gate)
Run `selftest/` before trusting the skill on new work: the bibliography gate must return NOT_FOUND on the planted fabricated DOI in `selftest/planted_refs.json`, and the exemplar in `example/` must compile to two pages. A gate that has never produced a FAIL proves nothing.

## Within ARCHON (any install)
This skill is ARCHON-native: each phase is a BTVER/R loop (builder ≠ verifier; every gate proven by first catching a planted defect) over a frozen SSOT, which is how ARCHON works everywhere. Map its four phases to your install's own agents and gates — the *roles* are universal even though exact agent IDs differ between ARCHON builds:
- **P1 journal targeting** → your journal-targeting / recommender agent, a live-metrics ranker (e.g. an `AG-JRN-*`-class agent).
- **P2 citation integrity** → your citation-verify / bibliography-verification stack (DOI existence + claim support; `archon_citation_verify`-class).
- **P3 language** → your prose / de-AI language gate (`prose-guard`-class) for the neutral impersonal voice and the em-dash budget.
- **P4 render-output** → your rendered-page verifier that inspects the actual PDF, not the object model (`AG-FMT-VERIFY`-class).

If your build names these differently, wire to your equivalents; where an agent is missing, the keyless `scripts/` here run standalone, so the skill still works. Throughout, keep the Unbreakable Rules: never invent a DOI or metric (flag `[VERIFY]`), SSOT-trace every claim, keep builder ≠ verifier, and demonstrate each gate's fail-path before trusting it.

---
*Built by Ian Scott Kinney with ARCHON.*
