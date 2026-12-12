import sys, pymupdf
pdf, png = sys.argv[1], sys.argv[2]
d = pymupdf.open(pdf)
txt = "".join(p.get_text() for p in d)
print("PAGES=", d.page_count)
markers = ["[VERIFY]", "Placeholder", "placeholder", "Ref A", "Ref B", "Ref C",
           "Journal One", "Journal Two", "Journal Three", "lorem", "VERIFY"]
leftovers = [m for m in markers if m in txt]
print("LEFTOVERS=", leftovers)
print("TOTAL_WORDS=", len(txt.split()))
# crude prose-vs-refs split: refs block starts at "Representative fit"
cut = txt.find("Representative fit")
prose = txt[:cut] if cut > 0 else txt
print("PROSE_WORDS=", len(prose.split()))
d[0].get_pixmap(dpi=150).save(png)
print("PNG=", png)
