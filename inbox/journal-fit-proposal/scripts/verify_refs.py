import sys, json, urllib.request, urllib.parse, time, re

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ARCHON-citation-verify/1.0 (academic)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))

def norm(s):
    return re.sub(r"[^a-z0-9 ]", " ", (s or "").lower()).split()

def overlap(a, b):
    sa, sb = set(norm(a)), set(norm(b))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)

refs = json.load(open(sys.argv[1], encoding="utf-8"))
out = []
for ref in refs:
    doi = (ref.get("doi") or "").strip()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi, flags=re.I).strip()
    rec = {"id": ref.get("id"), "doi": doi, "journal_expected": ref.get("journal")}
    if not doi:
        rec["verdict"] = "NO_DOI"; out.append(rec); continue
    try:
        data = fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi))
        m = data["message"]
        cr_title = (m.get("title") or [""])[0]
        cr_authors = m.get("author") or []
        cr_first = (cr_authors[0].get("family") if cr_authors else "") or ""
        cr_year = None
        for k in ("published-print", "published-online", "issued", "published"):
            dp = (m.get(k) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                cr_year = dp[0][0]; break
        cr_container = (m.get("container-title") or [""])[0]
        title_ov = overlap(cr_title, ref.get("title", ""))
        cont_ov = overlap(cr_container, ref.get("journal", ""))
        exp_first = ""
        src = ref.get("first_author") or ref.get("authors") or ""
        if src:
            exp_first = src.split(",")[0].split()[-1]
        first_ok = None
        if exp_first and cr_first:
            first_ok = exp_first.lower() in cr_first.lower() or cr_first.lower() in exp_first.lower()
        year_ok = True
        if ref.get("year") and cr_year:
            year_ok = abs(int(cr_year) - int(ref["year"])) <= 1
        ok = (title_ov >= 0.5 and (first_ok in (True, None)) and year_ok and cont_ov >= 0.3)
        rec.update({"verdict": "PASS" if ok else "REVIEW", "cr_title": cr_title, "cr_first_author": cr_first,
                    "cr_year": cr_year, "cr_container": cr_container, "title_overlap": round(title_ov, 2),
                    "container_overlap": round(cont_ov, 2), "first_author_ok": first_ok, "year_ok": year_ok})
    except urllib.error.HTTPError as e:
        rec["verdict"] = "NOT_FOUND" if e.code == 404 else ("HTTP_%d" % e.code)
    except Exception as e:
        rec["verdict"] = "ERROR"; rec["error"] = repr(e)
    out.append(rec); time.sleep(0.3)

json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=2, ensure_ascii=False)
for r in out:
    print("%-9s %-34s t%.2f c%.2f  %s" % (r.get("verdict"), (str(r.get("id")) or r.get("doi") or "")[:34],
          r.get("title_overlap") or 0, r.get("container_overlap") or 0, (r.get("cr_title") or "")[:48]))
