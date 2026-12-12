# journal-fit-proposal

**Built by Ian Scott Kinney with ARCHON.**

A portable "method + template" skill that turns a finished manuscript into a **two-page, black-and-white LaTeX/PDF journal-submission proposal**: a fresh, verified ranking of **3 target journals** (metrics + word limits), **3 verified references per journal**, a short feasibility read, and a **next-steps workplan**. Written in a **neutral, impersonal voice** — it analyses the paper and its publication path, and is faced by the researcher in their own correspondence.

> **This is the ARCHON-facing build**, for a fellow ARCHON operator on another machine. It keeps the ARCHON framing (BTVER/R gates, SSOT, the Unbreakable Rules) but names *roles*, not fixed agent IDs, so it drops into any ARCHON install even if the exact agent architecture differs. See **Installing into your ARCHON** below. The `example/` here is a generic, anonymized exemplar (no client data).

## Layout
- **Page 1** — ruled masthead (title at one uniform size + field), a short framing, a boxed "bottom line" callout, an at-a-glance comparison table, and the three journals as numbered entries (name / metrics / insight).
- **Page 2** — a framed Focus & feasibility panel, a **Workplan: next steps**, and a **Suggested bibliography** grouped by journal in standardized author-date style with **clickable DOIs**.

## Why it is a model product
- **Nothing invented.** Every journal metric is live-verified from an authoritative source or flagged `[VERIFY]`; every reference DOI is resolved against Crossref and rendered as a standardized citation; a planted fabricated DOI is caught, not shipped.
- **Independent verification.** Each phase closes on a check by a different pass than the one that built it, and every gate is proven to catch a planted defect (fail-path demonstrated).
- **Two pages, grayscale.** Distinctive editorial design, no hues; prints clean in black and white.
- **Portable.** Uses only keyless public APIs (OpenAlex, Crossref). No accounts, no keys.

## Contents
```
SKILL.md              the method (intake -> targeting -> bibliography -> draft -> render), with its gates
template.tex          parameterized two-page LaTeX template ({{SLOTS}} + required stamp)
scripts/
  openalex_journals.py  keyless journal metrics (ISSN, impact proxy, OA/APC) from OpenAlex
  verify_refs.py        keyless citation gate (Crossref DOI resolution + title/author/year/container match)
  verify_refs_full.py   keyless citation BUILDER: Crossref -> standardized author-date citation + clickable \doi{}
  render_check.py       rendered-page gate (page count, no leftovers, stamp present)
example/              a worked illustrative example (filled .tex + .pdf) — the golden fixture
selftest/            a planted fabricated reference the bibliography gate must catch
```

## Use
1. Extract the manuscript text; freeze its facts (title, field, N, methods, findings, contribution, cited journals).
2. `python scripts/openalex_journals.py out.json` for candidate metrics; verify Scopus quartile/CiteScore, WoS status, **word limit** (official author guidelines) and APC from authoritative pages. **Never bypass a bot-check**; flag anything unconfirmable `[VERIFY]`.
3. Pick 3 journals. For each, choose 3 recent on-topic articles and build the citations: `python scripts/verify_refs_full.py refs.json citations.json` (every DOI must PASS; a fabricated DOI returns NOT_FOUND; the output gives ready-to-paste author-date citations with clickable DOIs).
4. Fill `template.tex` — neutral voice, title at one size, set the stamp, paste the citations. Compile twice (for the page-total footer) and run `python scripts/render_check.py proposal.pdf page1.png` (must be 2 pages, no `[VERIFY]`, stamp present).

## Installing into your ARCHON
Your install may name its agents differently from the build this was written in — that is expected, and the skill is written for it.
1. Drop this folder into your ARCHON install's `skills/` directory (so it sits as `skills/journal-fit-proposal/`).
2. Run the self-test once (`selftest/` — see its `README`) to confirm the bibliography gate returns NOT_FOUND on the planted fabricated DOI and the exemplar in `example/` compiles to two pages. A gate that has never produced a FAIL proves nothing; run it before trusting the skill on live work.
3. Wire the four phases to your own agents and gates — the **Within ARCHON** section of `SKILL.md` maps each phase (journal targeting, citation integrity, prose/language, render-output) to the *role* it needs; exact agent IDs vary by build, so point each at your equivalent. Where an agent is missing, the keyless `scripts/` run standalone, so the skill works even before it is wired in.
4. Run it with `KICKOFF_PROMPT.md`: paste the prompt and attach a manuscript — everything else is derived from the paper (default targeting = balanced, default footer stamp = "Built with ARCHON"). Re-stamp the footer for your own attribution if you wish.

## Requirements
Python 3 (standard library only for the scripts; `pymupdf` for `render_check.py`), and a LaTeX engine (`pdflatex`/`xelatex`) with EB Garamond + TeX Gyre Heros (standard in TeX Live / MiKTeX) for the PDF.

---
*journal-fit-proposal — built by Ian Scott Kinney with ARCHON.*
