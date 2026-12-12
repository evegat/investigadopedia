import sys, json, urllib.request, urllib.parse, time, re, html

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ARCHON-cite/1.0 (academic)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))

def norm(s):
    return re.sub(r"[^a-z0-9 ]", " ", (s or "").lower()).split()

def overlap(a, b):
    sa, sb = set(norm(a)), set(norm(b))
    return len(sa & sb) / len(sa | sb) if sa and sb else 0.0

SPECIAL = [("\\", "\\textbackslash{}"), ("&", "\\&"), ("%", "\\%"), ("#", "\\#"),
           ("_", "\\_"), ("$", "\\$"), ("{", "\\{"), ("}", "\\}"),
           ("~", "\\textasciitilde{}"), ("^", "\\textasciicircum{}")]

def tex_escape(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s or ""))
    for a, b in SPECIAL:
        s = s.replace(a, b)
    return s.strip()

def fmt_authors(authors):
    out = []
    for a in authors:
        fam = (a.get("family") or "").strip()
        giv = (a.get("given") or "").strip()
        inits = " ".join(p[0] + "." for p in re.split(r"[\s\.\-]+", giv) if p) if giv else ""
        if fam:
            out.append((fam + ", " + inits).strip() if inits else fam)
    if not out:
        return ""
    if len(out) == 1:
        return out[0]
    return ", ".join(out[:-1]) + " and " + out[-1]

def citation(m, doi):
    title = tex_escape((m.get("title") or [""])[0])
    auth = tex_escape(fmt_authors(m.get("author") or []))
    year = None
    for k in ("published-print", "issued", "published-online", "published"):
        dp = (m.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            year = dp[0][0]; break
    cont = tex_escape((m.get("container-title") or [""])[0])
    vol, iss, page = m.get("volume"), m.get("issue"), m.get("page")
    seg = ""
    if vol and iss:
        seg = ", Vol.~%s No.~%s" % (vol, iss)
    elif vol:
        seg = ", Vol.~%s" % vol
    if page:
        seg += ", pp.~%s" % page
    if not vol and not page:
        seg += ", advance online publication"
    return "%s (%s), ``%s'', \\textit{%s}%s, \\href{https://doi.org/%s}{\\texttt{%s}}." % (
        auth, year or "n.d.", title, cont, seg, doi, doi)

refs = json.load(open(sys.argv[1], encoding="utf-8"))
out = []
for ref in refs:
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", (ref.get("doi") or "").strip(), flags=re.I)
    rec = {"id": ref.get("id"), "doi": doi}
    if not doi:
        rec["verdict"] = "NO_DOI"; out.append(rec); continue
    try:
        m = fetch("https://api.crossref.org/works/" + urllib.parse.quote(doi))["message"]
        crt = (m.get("title") or [""])[0]
        tov = overlap(crt, ref.get("title", ""))
        rec["verdict"] = "PASS" if tov >= 0.5 else "REVIEW"
        rec["title_overlap"] = round(tov, 2)
        rec["citation"] = citation(m, doi)
    except urllib.error.HTTPError as e:
        rec["verdict"] = "NOT_FOUND" if e.code == 404 else ("HTTP_%d" % e.code)
    except Exception as e:
        rec["verdict"] = "ERROR"; rec["error"] = repr(e)
    out.append(rec); time.sleep(0.3)

json.dump(out, open(sys.argv[2], "w", encoding="utf-8"), indent=2, ensure_ascii=False)
for r in out:
    print("%-9s %-10s t%s" % (r.get("verdict"), r.get("id"), r.get("title_overlap")))
    if r.get("citation"):
        print("   ", r["citation"])
