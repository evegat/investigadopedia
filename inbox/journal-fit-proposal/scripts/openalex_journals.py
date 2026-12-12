import sys, json, urllib.request, urllib.parse, time

CANDIDATES = [
    "Journal of Entrepreneurship in Emerging Economies",
    "International Journal of Gender and Entrepreneurship",
    "Journal of Enterprising Communities People and Places in the Global Economy",
    "Journal of Entrepreneurship and Public Policy",
    "Journal of Small Business and Enterprise Development",
    "Academia Revista Latinoamericana de Administracion",
    "International Journal of Entrepreneurial Behavior & Research",
    "Entrepreneurship & Regional Development",
    "International Small Business Journal",
    "Small Business Economics",
    "The International Journal of Entrepreneurship and Innovation",
    "Journal of Developmental Entrepreneurship",
    "Journal of Small Business & Entrepreneurship",
    "Management Research Journal of the Iberoamerican Academy of Management",
]

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "ARCHON-research/1.0 (academic journal fit)"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))

def search_source(name):
    q = urllib.parse.quote(name)
    url = "https://api.openalex.org/sources?search=%s&per-page=5" % q
    return fetch(url).get("results", [])

def g(d, *ks):
    for k in ks:
        d = (d or {}).get(k) if isinstance(d, dict) else None
    return d

rows = []
for name in CANDIDATES:
    try:
        res = search_source(name)
        if not res:
            rows.append({"query": name, "match": None}); continue
        best = res[0]
        for r in res:
            if (r.get("display_name") or "").lower().startswith(name.lower()[:20]):
                best = r; break
        ss = best.get("summary_stats") or {}
        rows.append({
            "query": name,
            "display_name": best.get("display_name"),
            "id": best.get("id"),
            "issn_l": best.get("issn_l"),
            "issn": best.get("issn"),
            "publisher": best.get("host_organization_name"),
            "country_code": best.get("country_code"),
            "works_count": best.get("works_count"),
            "2yr_mean_citedness": ss.get("2yr_mean_citedness"),
            "h_index": ss.get("h_index"),
            "i10_index": ss.get("i10_index"),
            "is_oa": best.get("is_oa"),
            "is_in_doaj": best.get("is_in_doaj"),
            "apc_usd": best.get("apc_usd"),
            "apc_prices": best.get("apc_prices"),
            "homepage_url": best.get("homepage_url"),
            "type": best.get("type"),
            "top_concepts": [c.get("display_name") for c in (best.get("x_concepts") or [])[:6]],
        })
        time.sleep(0.25)
    except Exception as e:
        rows.append({"query": name, "error": repr(e)})

out = sys.argv[1] if len(sys.argv) > 1 else "openalex_sources.json"
with open(out, "w", encoding="utf-8") as f:
    json.dump(rows, f, indent=2, ensure_ascii=False)

def fnum(x, fmt="%.2f"):
    return (fmt % x) if isinstance(x, (int, float)) else "NA"

print("%-46s | %-9s | %-6s | %-6s | %-4s | OA/DOAJ | %-9s | %s" % ("journal","issn","works","2yrMC","h","apc_usd","publisher"))
for r in rows:
    if r.get("display_name"):
        print("%-46s | %-9s | %-6s | %-6s | %-4s | %s/%s | %-9s | %s" % (
            (r["display_name"] or "")[:46], r.get("issn_l"), r.get("works_count"),
            fnum(r.get("2yr_mean_citedness")), r.get("h_index"),
            r.get("is_oa"), r.get("is_in_doaj"), str(r.get("apc_usd")), (r.get("publisher") or "")[:30]))
    else:
        print("%-46s | NO MATCH / %s" % ((r["query"])[:46], r.get("error")))
