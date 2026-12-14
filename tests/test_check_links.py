"""Unit tests for scripts/check_links.py (Python stdlib only)."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import check_links as cl  # noqa: E402


class FakeResponse:
    def __init__(self, status: int, final_url: str) -> None:
        self.status = status
        self._final_url = final_url

    def getcode(self) -> int:
        return self.status

    def geturl(self) -> str:
        return self._final_url

    def __enter__(self) -> FakeResponse:
        return self

    def __exit__(self, exc_type: object, exc: object, tb: object) -> bool:
        return False


class CheckLinksTests(unittest.TestCase):
    def test_head_200_returns_ok_without_get(self) -> None:
        seen_methods: list[str] = []

        def fake_opener(req: object, **kwargs: object) -> FakeResponse:
            method = req.get_method()  # type: ignore[attr-defined]
            seen_methods.append(method)
            return FakeResponse(200, "https://example.com/policy")

        res = cl.check_url(
            "acme", "Acme", "https://example.com/policy", opener=fake_opener
        )
        self.assertEqual(res.status, "OK")
        self.assertEqual(res.http_status, 200)
        self.assertEqual(res.method, "HEAD")
        self.assertEqual(seen_methods, ["HEAD"])

    def test_head_failure_falls_back_to_get_ok(self) -> None:
        seen_methods: list[str] = []

        def fake_opener(req: object, **kwargs: object) -> FakeResponse:
            method = req.get_method()  # type: ignore[attr-defined]
            seen_methods.append(method)
            if method == "HEAD":
                raise urllib.error.HTTPError(
                    req.full_url, 405, "Method Not Allowed", {}, None  # type: ignore[attr-defined]
                )
            return FakeResponse(200, "https://example.com/policy")

        res = cl.check_url(
            "acme", "Acme", "https://example.com/policy", opener=fake_opener
        )
        self.assertEqual(res.status, "OK")
        self.assertEqual(res.http_status, 200)
        self.assertEqual(res.method, "GET")
        self.assertEqual(seen_methods, ["HEAD", "GET"])

    def test_waf_codes_classified_as_waf_warn(self) -> None:
        for code in (400, 403, 429):
            def fake_opener(req: object, *, _code: int = code, **kwargs: object) -> FakeResponse:
                raise urllib.error.HTTPError(
                    req.full_url, _code, "Blocked", {}, None  # type: ignore[attr-defined]
                )

            res = cl.check_url(
                "acme", "Acme", "https://example.com/policy", opener=fake_opener
            )
            self.assertEqual(res.status, "WAF_WARN")
            self.assertEqual(res.http_status, code)

    def test_404_410_and_dns_errors_classified_as_broken(self) -> None:
        for code in (404, 410):
            def fake_http_err(req: object, *, _code: int = code, **kwargs: object) -> FakeResponse:
                raise urllib.error.HTTPError(
                    req.full_url, _code, "Not Found", {}, None  # type: ignore[attr-defined]
                )

            res = cl.check_url(
                "acme", "Acme", "https://example.com/missing", opener=fake_http_err
            )
            self.assertEqual(res.status, "BROKEN")
            self.assertEqual(res.http_status, code)

        def fake_dns_err(req: object, **kwargs: object) -> FakeResponse:
            raise urllib.error.URLError("nodename nor servname provided")

        res = cl.check_url(
            "acme", "Acme", "https://does-not-exist.invalid/", opener=fake_dns_err
        )
        self.assertEqual(res.status, "BROKEN")
        self.assertIsNone(res.http_status)
        self.assertIn("URLError", res.detail)

    def test_cli_exit_codes_for_waf_warn_and_broken(self) -> None:
        dataset = {
            "schema_version": "2.0.0",
            "companies": [
                {
                    "company_id": "ok-co",
                    "company": "OkCo",
                    "source_url": "https://ok.example/policy",
                },
                {
                    "company_id": "waf-co",
                    "company": "WafCo",
                    "source_url": "https://waf.example/policy",
                },
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            data_path = Path(tmp) / "policies.json"
            data_path.write_text(json.dumps(dataset), encoding="utf-8")

            waf_results = [
                cl.LinkCheckResult("ok-co", "OkCo", "https://ok.example/policy", "OK", 200, "HEAD", "HTTP 200"),
                cl.LinkCheckResult("waf-co", "WafCo", "https://waf.example/policy", "WAF_WARN", 403, "GET", "HTTP 403 Forbidden"),
            ]
            with (
                mock.patch.object(cl, "check_all_links", return_value=waf_results),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(cl.main(["--data", str(data_path)]), 0)
                self.assertEqual(cl.main(["--data", str(data_path), "--strict-waf"]), 1)

            broken_results = [
                cl.LinkCheckResult("ok-co", "OkCo", "https://ok.example/policy", "OK", 200, "HEAD", "HTTP 200"),
                cl.LinkCheckResult("waf-co", "WafCo", "https://waf.example/policy", "BROKEN", 404, "GET", "HTTP 404 Not Found"),
            ]
            with (
                mock.patch.object(cl, "check_all_links", return_value=broken_results),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                self.assertEqual(cl.main(["--data", str(data_path)]), 1)


if __name__ == "__main__":
    unittest.main()
