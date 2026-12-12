# Kickoff prompt — journal-fit-proposal skill

Paste the block below and attach the manuscript — that is all. The skill takes
everything else from the manuscript itself; there is nothing to fill in.

---

Use the **journal-fit-proposal** skill to build a two-page, black-and-white LaTeX/PDF journal-submission proposal for the **attached manuscript**. Take everything from the manuscript itself: its field, topic, design, findings, and the journals it already cites drive the whole brief. Apply these defaults without asking: targeting = **balanced**; footer stamp = **Built with ARCHON** (the brief stays neutral; no operator or author name); working language = **English**.

Follow the skill's method and its gates exactly:

1. **Freeze the SSOT** from the manuscript (title, field, design, N, estimator, headline findings with exact numbers, stated contribution and limitations, and the journals its reference list already engages). Verify every fact against the source; zero checkable items is a FAIL.
2. **Target three journals, fresh and independent.** Do not privilege any journal because of a filename or a guess. For each finalist, verify from an authoritative page: Scopus CiteScore + Scimago quartile (note the *management-category* quartile, not just the best one), WoS index type (ESCI vs SSCI/SCIE), the article word limit from the official author guidelines, and OA/APC. Anything you cannot confirm from a real source → `[VERIFY]`, never a guess. **Never bypass a bot-check / CAPTCHA** — read blocked pages in a real browser (Claude-in-Chrome) or use an authoritative alternative.
3. **Three references per journal**, each resolved on Crossref and rendered as a standardized author-date citation with a **clickable DOI** (`scripts/verify_refs_full.py`). No invented DOIs; a planted fabrication must come back NOT_FOUND.
4. **Draft the two-page brief** in a **neutral, impersonal voice** — no "you", no "the author(s)", no "we"/"our". Title at one uniform size; grayscale only. Page 1: masthead, framing, "bottom line" callout, at-a-glance table, the three journal entries. Page 2: Focus & feasibility, a Workplan (next steps), and the Suggested bibliography.
5. **Render and gate.** Compile twice (for the page-total footer); confirm exactly 2 pages, no leftover placeholders, references grouped by venue (not fused), the stamp centered, DOIs clickable.

Run every phase as a **BTVER/R loop** (builder ≠ verifier; prove each gate by catching a planted defect first): SSOT fidelity, journal-fact integrity, citation integrity, prose/neutrality (prose-guard, em-dash ≤ 1), rendered page.

**Deliver:** `PROPOSAL_<name>.pdf` (+ `.tex`), the scored targeting analysis, and the verified-citation set. Report what was verified, what is flagged `[VERIFY]`, and the suggested venue order.

---

*Notes.* The skill is portable (keyless OpenAlex + Crossref). A worked internal exemplar is in `example/`; the shareable package ships a generic, anonymized example. Run `selftest/` once before trusting the skill on new work.
