#!/usr/bin/env python3
"""Check primary-source URLs in data/policies.json for link rot.

Zero external dependencies (Python 3 standard library only).

Classification:
- OK: HTTP 2xx or 3xx response
- WAF_WARN: HTTP 400, 403, or 429 (common corporate WAF / bot protection); exits 0 unless --strict-waf
- BROKEN: HTTP 404, 410, other non-2xx/3xx errors, or DNS/TLS/connection/timeout failures; exits 1

Usage:
    python3 scripts/check_links.py
    python3 scripts/check_links.py --strict-waf
"""

from __future__ import annotations

import argparse
import concurrent.futures
import http.client
import json
import ssl
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "policies.json"

DEFAULT_TIMEOUT_SECONDS = 15.0
DEFAULT_MAX_WORKERS = 8

WAF_STATUS_CODES = frozenset({400, 403, 429})

BROWSER_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "application/pdf;q=0.8,*/*;q=0.7"
    ),
    "Accept-Language": "en-US,en;q=0.9",
}


@dataclass(frozen=True)
class LinkCheckResult:
    company_id: str
    company: str
    url: str
    status: str  # "OK", "WAF_WARN", "BROKEN"
    http_status: int | None
    method: str
    detail: str


def classify_http_status(code: int) -> str:
    if 200 <= code < 400:
        return "OK"
    if code in WAF_STATUS_CODES:
        return "WAF_WARN"
    return "BROKEN"


def _probe_once(
    url: str,
    method: str,
    *,
    timeout: float,
    opener: Callable[..., Any],
    context: ssl.SSLContext | None,
) -> tuple[int | None, str]:
    req = urllib.request.Request(url, headers=BROWSER_HEADERS, method=method)
    try:
        kwargs: dict[str, Any] = {"timeout": timeout}
        if context is not None:
            kwargs["context"] = context
        with opener(req, **kwargs) as resp:
            code = getattr(resp, "status", None)
            if code is None:
                code = resp.getcode()
            final_url = resp.geturl() if hasattr(resp, "geturl") else url
            detail = f"HTTP {code}"
            if final_url and final_url != url:
                detail = f"HTTP {code} -> {final_url}"
            return int(code), detail
    except urllib.error.HTTPError as exc:
        reason = str(exc.reason or "").strip()
        detail = f"HTTP {exc.code} {reason}".strip()
        return int(exc.code), detail
    except urllib.error.URLError as exc:
        return None, f"URLError: {exc.reason}"
    except (http.client.HTTPException, TimeoutError, OSError) as exc:
        return None, f"{type(exc).__name__}: {exc}"


def check_url(
    company_id: str,
    company: str,
    url: str,
    *,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    opener: Callable[..., Any] = urllib.request.urlopen,
    context: ssl.SSLContext | None = None,
) -> LinkCheckResult:
    head_code, head_detail = _probe_once(
        url, "HEAD", timeout=timeout, opener=opener, context=context
    )
    if head_code is not None and classify_http_status(head_code) == "OK":
        return LinkCheckResult(
            company_id=company_id,
            company=company,
            url=url,
            status="OK",
            http_status=head_code,
            method="HEAD",
            detail=head_detail,
        )

    get_code, get_detail = _probe_once(
        url, "GET", timeout=timeout, opener=opener, context=context
    )
    if get_code is not None:
        return LinkCheckResult(
            company_id=company_id,
            company=company,
            url=url,
            status=classify_http_status(get_code),
            http_status=get_code,
            method="GET",
            detail=get_detail,
        )

    return LinkCheckResult(
        company_id=company_id,
        company=company,
        url=url,
        status="BROKEN",
        http_status=None,
        method="GET",
        detail=get_detail,
    )


def check_all_links(
    companies: list[dict[str, Any]],
    *,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
    max_workers: int = DEFAULT_MAX_WORKERS,
    opener: Callable[..., Any] = urllib.request.urlopen,
    context: ssl.SSLContext | None = None,
) -> list[LinkCheckResult]:
    if not companies:
        return []

    ssl_context = context if context is not None else ssl.create_default_context()
    worker_count = max(1, min(max_workers, len(companies)))
    results: list[LinkCheckResult | None] = [None] * len(companies)

    with concurrent.futures.ThreadPoolExecutor(max_workers=worker_count) as pool:
        future_to_idx = {
            pool.submit(
                check_url,
                entry["company_id"],
                entry["company"],
                entry["source_url"],
                timeout=timeout,
                opener=opener,
                context=ssl_context,
            ): idx
            for idx, entry in enumerate(companies)
        }
        for future in concurrent.futures.as_completed(future_to_idx):
            idx = future_to_idx[future]
            results[idx] = future.result()

    return [r for r in results if r is not None]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check every primary-source URL in data/policies.json for link rot."
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=DATA_PATH,
        help="Path to policies JSON file (default: data/policies.json).",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=DEFAULT_TIMEOUT_SECONDS,
        help=f"Per-request timeout in seconds (default: {DEFAULT_TIMEOUT_SECONDS}).",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=DEFAULT_MAX_WORKERS,
        help=f"Concurrent HTTP worker threads (default: {DEFAULT_MAX_WORKERS}).",
    )
    parser.add_argument(
        "--strict-waf",
        action="store_true",
        help="Treat WAF_WARN responses (HTTP 400, 403, 429) as failures (exit 1).",
    )
    args = parser.parse_args(argv)

    if not args.data.exists():
        print(f"ERROR: {args.data} does not exist.", file=sys.stderr)
        return 1

    try:
        data = json.loads(args.data.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {args.data}: {exc}", file=sys.stderr)
        return 1

    companies = data.get("companies")
    if not isinstance(companies, list) or not companies:
        print("ERROR: 'companies' must be a non-empty list.", file=sys.stderr)
        return 1

    results = check_all_links(
        companies,
        timeout=args.timeout,
        max_workers=args.workers,
    )

    ok_results = [r for r in results if r.status == "OK"]
    waf_results = [r for r in results if r.status == "WAF_WARN"]
    broken_results = [r for r in results if r.status == "BROKEN"]

    for r in results:
        print(f"[{r.status:8s}] {r.company} ({r.company_id}) [{r.method}] {r.detail} | {r.url}")

    print(
        f"\nSummary: {len(ok_results)} OK, {len(waf_results)} WAF_WARN, "
        f"{len(broken_results)} BROKEN ({len(results)} total)"
    )

    if waf_results:
        print("\nWAF warnings (manual check recommended; non-blocking unless --strict-waf):")
        for r in waf_results:
            print(f"  - {r.company} ({r.company_id}): {r.detail} ({r.url})")

    if broken_results:
        print("\nBroken links:", file=sys.stderr)
        for r in broken_results:
            print(f"  - {r.company} ({r.company_id}): {r.detail} ({r.url})", file=sys.stderr)
        return 1

    if args.strict_waf and waf_results:
        print(
            f"\nERROR: Failing due to {len(waf_results)} WAF_WARN response(s) under --strict-waf.",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
