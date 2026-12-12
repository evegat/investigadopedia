# self-test (BTVER/R fail-path)

Run before trusting the skill. A gate that has never produced a FAIL proves nothing.

## Bibliography gate
```
python ../scripts/verify_refs.py planted_refs.json verdicts.json
```
**Expected:** `real-1` PASS, `real-2` PASS, **`FABRICATED` NOT_FOUND**. If the fabricated DOI does not come back NOT_FOUND, the citation gate is broken — stop.

## Render gate
```
pdflatex ../example/example_proposal.tex
pdflatex ../example/example_proposal.tex
python ../scripts/render_check.py example_proposal.pdf page1.png
```
**Expected:** `PAGES= 2`, `LEFTOVERS= []`. The exemplar must compile to two pages with the stamp present (compile twice for the page-total footer).

## Citation builder
```
python ../scripts/verify_refs_full.py refs.json citations.json
```
Confirms every DOI resolves on Crossref and emits standardized author-date citations with clickable `\doi{}` links; a fabricated DOI returns NOT_FOUND.
