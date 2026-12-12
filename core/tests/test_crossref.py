"""
Pruebas unitarias offline para el resolvedor y verificador de referencias Crossref.
Incluye verificación explícita del fail-path (DOI fabricado -> NOT_FOUND).
"""

import unittest
import urllib.error

from investigadopedia.harvest.crossref import (
    build_author_date_citation,
    clean_doi,
    token_overlap,
    verify_reference,
    verify_references_batch,
)


def _mock_fetcher(doi: str):
    if doi == "10.4067/s0250-71612023000100001":
        return {
            "message": {
                "title": ["Gobernanza metropolitana y segregación urbana en Chile"],
                "author": [
                    {"family": "Pérez", "given": "María José"},
                    {"family": "González", "given": "Carlos"},
                ],
                "published-print": {"date-parts": [[2023, 5]]},
                "container-title": ["EURE (Santiago)"],
                "volume": "49",
                "issue": "147",
                "page": "1-24",
            }
        }
    if doi == "10.9999/fabricated-0000":
        raise urllib.error.HTTPError(
            url=f"https://api.crossref.org/works/{doi}",
            code=404,
            msg="Not Found",
            hdrs=None,
            fp=None,
        )
    raise urllib.error.HTTPError(
        url=f"https://api.crossref.org/works/{doi}",
        code=503,
        msg="Service Unavailable",
        hdrs=None,
        fp=None,
    )


class TestCrossrefVerifier(unittest.TestCase):

    def test_clean_doi(self):
        self.assertEqual(clean_doi("https://doi.org/10.4067/S0250-7161"), "10.4067/S0250-7161")
        self.assertEqual(clean_doi("http://dx.doi.org/10.1000/xyz"), "10.1000/xyz")
        self.assertEqual(clean_doi("DOI: 10.1000/xyz "), "10.1000/xyz")
        self.assertEqual(clean_doi(None), "")

    def test_token_overlap_spanish_accents(self):
        ov = token_overlap(
            "Gobernanza metropolitana y segregación urbana en Chile",
            "gobernanza metropolitana y segregacion urbana en chile",
        )
        self.assertEqual(ov, 1.0)

    def test_verify_reference_pass_and_citation(self):
        ref = {
            "id": "eure-2023",
            "doi": "https://doi.org/10.4067/s0250-71612023000100001",
            "title": "Gobernanza metropolitana y segregacion urbana en Chile",
            "journal": "EURE Santiago",
            "first_author": "Perez",
            "year": 2023,
        }
        res = verify_reference(ref, fetcher=_mock_fetcher)
        self.assertEqual(res["verdict"], "PASS")
        self.assertEqual(res["title_overlap"], 1.0)
        self.assertTrue(res["first_author_ok"])
        self.assertTrue(res["year_ok"])
        self.assertIn("Pérez, M. J. & González, C. (2023).", res["citation"])
        self.assertIn("https://doi.org/10.4067/s0250-71612023000100001", res["citation"])

    def test_verify_reference_fabricated_doi_not_found(self):
        ref = {
            "id": "FABRICATED",
            "doi": "10.9999/fabricated-0000",
            "title": "Nonexistent paper",
            "journal": "Fake Journal",
        }
        res = verify_reference(ref, fetcher=_mock_fetcher)
        self.assertEqual(res["verdict"], "NOT_FOUND")

    def test_verify_reference_mismatch_returns_review(self):
        ref = {
            "id": "mismatch",
            "doi": "10.4067/s0250-71612023000100001",
            "title": "Completely different physics paper about neutrinos",
            "journal": "Journal of Quantum Mechanics",
            "year": 2023,
        }
        res = verify_reference(ref, fetcher=_mock_fetcher)
        self.assertEqual(res["verdict"], "REVIEW")
        self.assertLess(res["title_overlap"], 0.5)

    def test_verify_reference_no_doi(self):
        res = verify_reference({"id": "missing", "title": "Sin DOI"}, fetcher=_mock_fetcher)
        self.assertEqual(res["verdict"], "NO_DOI")

    def test_verify_references_batch(self):
        refs = [
            {
                "id": "ok-1",
                "doi": "10.4067/s0250-71612023000100001",
                "title": "Gobernanza metropolitana y segregacion urbana en Chile",
                "journal": "EURE Santiago",
                "year": 2023,
            },
            {
                "id": "bad-1",
                "doi": "10.9999/fabricated-0000",
                "title": "Invented",
                "journal": "Nowhere",
            },
        ]
        results = verify_references_batch(refs, delay_seconds=0.0, fetcher=_mock_fetcher)
        self.assertEqual([r["verdict"] for r in results], ["PASS", "NOT_FOUND"])

    def test_build_author_date_citation_handles_missing_fields(self):
        citation = build_author_date_citation({"title": ["Nota Editorial"]}, "10.1000/test")
        self.assertEqual(citation, "(s.f.). Nota Editorial. https://doi.org/10.1000/test")


if __name__ == "__main__":
    unittest.main()
