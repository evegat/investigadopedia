"""
Resolvedor y verificador de referencias vía Crossref para Investigadopedia.
Adaptado del gate bibliográfico de journal-fit-proposal (Ian Scott Kinney / ARCHON)
con normalización Unicode segura para español y portugués.
Stdlib puro (Python 3.8+, sin dependencias externas ni claves de API).
"""

import json
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Callable, Dict, List, Optional


DEFAULT_USER_AGENT = "Investigadopedia-Crossref-Verifier/1.0 (academic; mailto:investigadopedia@evegat.cl)"


def clean_doi(doi: Optional[str]) -> str:
    """Limpia prefijos URL o 'doi:' y retorna el identificador DOI puro."""
    if not doi:
        return ""
    cleaned = doi.strip()
    cleaned = re.sub(r"^https?://(dx\.)?doi\.org/", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"^doi:\s*", "", cleaned, flags=re.IGNORECASE)
    return cleaned.strip()


def _normalize_tokens(text: Optional[str]) -> List[str]:
    """Normaliza texto eliminando diacríticos y signos para comparación robusta en ES/PT/EN."""
    if not text:
        return []
    decomposed = unicodedata.normalize("NFKD", text)
    ascii_folded = "".join(ch for ch in decomposed if not unicodedata.combining(ch))
    return re.sub(r"[^a-z0-9 ]", " ", ascii_folded.lower()).split()


def token_overlap(a: Optional[str], b: Optional[str]) -> float:
    """Calcula similitud de Jaccard sobre tokens normalizados."""
    sa, sb = set(_normalize_tokens(a)), set(_normalize_tokens(b))
    if not sa or not sb:
        return 0.0
    return len(sa & sb) / len(sa | sb)


def fetch_crossref_work(
    doi: str,
    timeout: int = 30,
    mailto: Optional[str] = None,
) -> Dict[str, Any]:
    """Consulta un DOI en la API pública de Crossref sin clave."""
    cleaned = clean_doi(doi)
    url = "https://api.crossref.org/works/" + urllib.parse.quote(cleaned, safe="")
    if mailto:
        url += "?" + urllib.parse.urlencode({"mailto": mailto})
    req = urllib.request.Request(url, headers={"User-Agent": DEFAULT_USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _extract_year(message: Dict[str, Any]) -> Optional[int]:
    for key in ("published-print", "published-online", "issued", "published"):
        date_parts = (message.get(key) or {}).get("date-parts")
        if date_parts and date_parts[0] and date_parts[0][0]:
            try:
                return int(date_parts[0][0])
            except (TypeError, ValueError):
                continue
    return None


def _format_authors(authors: List[Dict[str, Any]]) -> str:
    formatted: List[str] = []
    for author in authors:
        family = (author.get("family") or "").strip()
        given = (author.get("given") or "").strip()
        if family and given:
            initials = " ".join(f"{part[0]}." for part in given.split() if part)
            formatted.append(f"{family}, {initials}")
        elif family:
            formatted.append(family)
        elif author.get("name"):
            formatted.append(str(author["name"]).strip())
    if not formatted:
        return ""
    if len(formatted) == 1:
        return formatted[0]
    if len(formatted) == 2:
        return f"{formatted[0]} & {formatted[1]}"
    return ", ".join(formatted[:-1]) + f", & {formatted[-1]}"


def build_author_date_citation(message: Dict[str, Any], doi: str) -> str:
    """Construye una cita autor-fecha estandarizada con URL DOI clicable."""
    authors_str = _format_authors(message.get("author") or [])
    year = _extract_year(message) or "s.f."
    title = ((message.get("title") or [""])[0] or "").strip()
    container = ((message.get("container-title") or [""])[0] or "").strip()
    volume = (message.get("volume") or "").strip()
    issue = (message.get("issue") or "").strip()
    page = (message.get("page") or "").strip()

    parts: List[str] = []
    if authors_str:
        parts.append(f"{authors_str} ({year}).")
    else:
        parts.append(f"({year}).")
    if title:
        parts.append(f"{title}.")
    venue_bits = []
    if container:
        venue_bits.append(container)
    if volume:
        vol_str = f"{volume}({issue})" if issue else volume
        venue_bits.append(vol_str)
    if page:
        venue_bits.append(page)
    if venue_bits:
        parts.append(", ".join(venue_bits) + ".")
    parts.append(f"https://doi.org/{clean_doi(doi)}")
    return " ".join(parts)


def verify_reference(
    ref: Dict[str, Any],
    fetcher: Optional[Callable[[str], Dict[str, Any]]] = None,
) -> Dict[str, Any]:
    """
    Verifica una referencia bibliográfica contra Crossref.

    Espera un diccionario con claves opcionales:
      - id, doi, title, journal, first_author / authors, year
    Retorna un diccionario con verdict en:
      PASS | REVIEW | NOT_FOUND | NO_DOI | HTTP_<code> | ERROR
    """
    doi = clean_doi(ref.get("doi"))
    rec: Dict[str, Any] = {
        "id": ref.get("id"),
        "doi": doi,
        "journal_expected": ref.get("journal"),
    }
    if not doi:
        rec["verdict"] = "NO_DOI"
        return rec

    fetch_fn = fetcher or fetch_crossref_work
    try:
        data = fetch_fn(doi)
        msg = data.get("message") or {}
        cr_title = (msg.get("title") or [""])[0]
        cr_authors = msg.get("author") or []
        cr_first = (cr_authors[0].get("family") if cr_authors else "") or ""
        cr_year = _extract_year(msg)
        cr_container = (msg.get("container-title") or [""])[0]

        exp_title = ref.get("title") or ""
        exp_journal = ref.get("journal") or ""
        title_ov = token_overlap(cr_title, exp_title) if exp_title else 1.0
        cont_ov = token_overlap(cr_container, exp_journal) if exp_journal else 1.0

        exp_first = ""
        src_author = ref.get("first_author") or ref.get("authors") or ""
        if src_author:
            exp_first = src_author.split(",")[0].split()[-1]

        first_ok: Optional[bool] = None
        if exp_first and cr_first:
            ef_norm = "".join(_normalize_tokens(exp_first))
            cf_norm = "".join(_normalize_tokens(cr_first))
            first_ok = bool(ef_norm and cf_norm and (ef_norm in cf_norm or cf_norm in ef_norm))

        year_ok = True
        if ref.get("year") and cr_year:
            year_ok = abs(int(cr_year) - int(ref["year"])) <= 1

        ok = (
            title_ov >= 0.5
            and (first_ok in (True, None))
            and year_ok
            and cont_ov >= 0.3
        )
        rec.update({
            "verdict": "PASS" if ok else "REVIEW",
            "cr_title": cr_title,
            "cr_first_author": cr_first,
            "cr_year": cr_year,
            "cr_container": cr_container,
            "title_overlap": round(title_ov, 2),
            "container_overlap": round(cont_ov, 2),
            "first_author_ok": first_ok,
            "year_ok": year_ok,
            "citation": build_author_date_citation(msg, doi),
        })
    except urllib.error.HTTPError as exc:
        rec["verdict"] = "NOT_FOUND" if exc.code == 404 else f"HTTP_{exc.code}"
    except Exception as exc:
        rec["verdict"] = "ERROR"
        rec["error"] = repr(exc)

    return rec


def verify_references_batch(
    refs: List[Dict[str, Any]],
    delay_seconds: float = 0.25,
    fetcher: Optional[Callable[[str], Dict[str, Any]]] = None,
) -> List[Dict[str, Any]]:
    """Verifica un lote de referencias aplicando pausa cortés entre llamadas."""
    results: List[Dict[str, Any]] = []
    for idx, ref in enumerate(refs):
        results.append(verify_reference(ref, fetcher=fetcher))
        if delay_seconds > 0 and idx < len(refs) - 1:
            time.sleep(delay_seconds)
    return results
