#!/usr/bin/env python3
"""Validate data/policies.json and deterministically render README.md, data/policies.csv, and .github/assets/stance-breakdown.svg.

Zero external dependencies (Python 3 standard library only).

Usage:
    python3 scripts/validate_and_render.py          # Validate and render README.md, CSV, and SVG
    python3 scripts/validate_and_render.py --check  # Validate and verify generated files are in sync
"""

from __future__ import annotations

import argparse
import csv
import datetime
import io
import json
import re
import sys
from pathlib import Path
from typing import Any
from urllib.parse import urlparse
from xml.sax.saxutils import escape as xml_escape

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = REPO_ROOT / "data" / "policies.json"
CSV_PATH = REPO_ROOT / "data" / "policies.csv"
README_PATH = REPO_ROOT / "README.md"
SVG_PATH = REPO_ROOT / ".github" / "assets" / "stance-breakdown.svg"

RAW_DATA_BASE_URL = (
    "https://raw.githubusercontent.com/normalformhq/tech-interview-ai-policies/main/data"
)
TRACKER_URL = "https://www.normalform.io/companies/ai-policies"
ISSUES_NEW_URL = (
    "https://github.com/normalformhq/tech-interview-ai-policies/issues/new/choose"
)

ALLOWED_STANCES = ("allowed", "varies_by_round", "restricted")
ALLOWED_SCOPES = ("company_wide", "role_specific", "track_specific")

STANCE_SUMMARY_LABELS = {
    "allowed": "Allowed",
    "varies_by_round": "Varies by round",
    "restricted": "Restricted",
}
STANCE_TABLE_LABELS = {
    "allowed": "Allowed",
    "varies_by_round": "Varies",
    "restricted": "Restricted",
}
STANCE_MEANINGS = {
    "allowed": "Official policy permits AI tools in live coding rounds",
    "varies_by_round": "AI tools are permitted in specific rounds, assessments, or tracks and restricted elsewhere",
    "restricted": "Live interviews and assessments prohibit AI tools unless explicitly authorized",
}

BLOCKED_DOMAINS = (
    "teamblind.com",
    "glassdoor.com",
    "levels.fyi",
    "reddit.com",
    "leetcode.com",
    "1point3acres.com",
    "quora.com",
    "medium.com",
    "x.com",
    "twitter.com",
    "news.ycombinator.com",
    "youtube.com",
    "substack.com",
    "interviewquery.com",
    "tryexponent.com",
    "prepfully.com",
    "igotanoffer.com",
    "interviewing.io",
)

FORBIDDEN_URL_CHARS = ("(", ")", "|", "<", ">")

REQUIRED_TOP_LEVEL_KEYS = ("schema_version", "companies")
REQUIRED_ENTRY_KEYS = (
    "company_id",
    "company",
    "scope",
    "scope_note",
    "stance",
    "live_allowed",
    "prep_allowed",
    "allowed_tools",
    "allowed_round",
    "environment",
    "enforcement",
    "summary",
    "details",
    "source_url",
    "source_label",
    "observed_on",
)

CSV_COLUMNS = REQUIRED_ENTRY_KEYS

MAX_SUMMARY_LENGTH = 165
MAX_SCOPE_NOTE_LENGTH = 40

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def parse_iso_date(value: Any) -> datetime.date | None:
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def is_blocked_domain(hostname: str) -> str | None:
    host = hostname.lower().rstrip(".")
    for blocked in BLOCKED_DOMAINS:
        if host == blocked or host.endswith("." + blocked):
            return blocked
    return None


def validate_url(url: Any) -> str | None:
    if not isinstance(url, str) or not url.strip():
        return "must be a non-empty string"
    if url != url.strip() or any(ch.isspace() for ch in url):
        return "must not contain whitespace"
    for bad_char in FORBIDDEN_URL_CHARS:
        if bad_char in url:
            return f"must not contain '{bad_char}'"
    parsed = urlparse(url)
    if parsed.scheme != "https":
        return "must use https://"
    if not parsed.hostname or "." not in parsed.hostname:
        return "must include a valid hostname"
    blocked = is_blocked_domain(parsed.hostname)
    if blocked is not None:
        return f"points to blocked third-party domain '{blocked}'; primary company sources only"
    return None


def _is_non_empty_single_line(value: Any) -> bool:
    return (
        isinstance(value, str)
        and bool(value.strip())
        and value == value.strip()
        and "\n" not in value
        and "\r" not in value
    )


def validate_data(
    data: Any, *, today: datetime.date | None = None
) -> list[str]:
    errors: list[str] = []
    reference_today = today if today is not None else datetime.date.today()

    if not isinstance(data, dict):
        return ["Top-level JSON value must be an object."]

    missing_top = [k for k in REQUIRED_TOP_LEVEL_KEYS if k not in data]
    extra_top = [k for k in data if k not in REQUIRED_TOP_LEVEL_KEYS]
    if missing_top:
        errors.append(f"Missing top-level keys: {', '.join(missing_top)}")
    if extra_top:
        errors.append(f"Unexpected top-level keys: {', '.join(sorted(extra_top))}")

    schema_version = data.get("schema_version")
    if not _is_non_empty_single_line(schema_version):
        errors.append("Top-level 'schema_version' must be a non-empty single-line string.")

    companies = data.get("companies")
    if not isinstance(companies, list) or not companies:
        errors.append("Top-level 'companies' must be a non-empty list.")
        return errors

    seen_ids: set[str] = set()
    seen_names: set[str] = set()
    sort_keys: list[tuple[str, str]] = []

    for idx, entry in enumerate(companies):
        label = f"companies[{idx}]"
        if not isinstance(entry, dict):
            errors.append(f"{label}: entry must be an object.")
            continue

        cid = entry.get("company_id")
        if isinstance(cid, str) and cid.strip():
            label = f"companies[{idx}] ({cid})"

        missing_keys = [k for k in REQUIRED_ENTRY_KEYS if k not in entry]
        extra_keys = [k for k in entry if k not in REQUIRED_ENTRY_KEYS]
        if missing_keys:
            errors.append(f"{label}: missing required keys: {', '.join(missing_keys)}")
        if extra_keys:
            errors.append(f"{label}: unexpected keys: {', '.join(sorted(extra_keys))}")

        if not isinstance(cid, str) or not SLUG_RE.match(cid):
            errors.append(f"{label}: 'company_id' must be a lowercase kebab-case slug.")
        elif cid in seen_ids:
            errors.append(f"{label}: duplicate company_id '{cid}'.")
        else:
            seen_ids.add(cid)

        company = entry.get("company")
        if not _is_non_empty_single_line(company):
            errors.append(f"{label}: 'company' must be a non-empty trimmed single-line string.")
        else:
            lower_name = company.lower()
            if lower_name in seen_names:
                errors.append(f"{label}: duplicate company name '{company}'.")
            seen_names.add(lower_name)
            sort_keys.append((lower_name, company))

        scope = entry.get("scope")
        scope_note = entry.get("scope_note")
        if scope not in ALLOWED_SCOPES:
            errors.append(
                f"{label}: 'scope' must be one of {', '.join(ALLOWED_SCOPES)} (got {scope!r})."
            )
        elif scope == "company_wide":
            if scope_note is not None:
                errors.append(f"{label}: 'scope_note' must be null when scope is 'company_wide'.")
        else:
            if not _is_non_empty_single_line(scope_note):
                errors.append(
                    f"{label}: 'scope_note' must be a non-empty trimmed single-line string when scope is {scope!r}."
                )
            elif len(scope_note) > MAX_SCOPE_NOTE_LENGTH:
                errors.append(
                    f"{label}: 'scope_note' exceeds {MAX_SCOPE_NOTE_LENGTH} characters ({len(scope_note)})."
                )

        stance = entry.get("stance")
        if stance not in ALLOWED_STANCES:
            errors.append(
                f"{label}: 'stance' must be one of {', '.join(ALLOWED_STANCES)} (got {stance!r})."
            )

        for bool_field in ("live_allowed", "prep_allowed"):
            val = entry.get(bool_field)
            if val is not None and not isinstance(val, bool):
                errors.append(f"{label}: '{bool_field}' must be true, false, or null.")

        allowed_tools = entry.get("allowed_tools")
        if not isinstance(allowed_tools, list):
            errors.append(f"{label}: 'allowed_tools' must be a list of strings.")
        else:
            seen_tools: set[str] = set()
            for tool in allowed_tools:
                if not _is_non_empty_single_line(tool):
                    errors.append(
                        f"{label}: every item in 'allowed_tools' must be a non-empty trimmed single-line string."
                    )
                    break
                low_tool = tool.lower()
                if low_tool in seen_tools:
                    errors.append(f"{label}: duplicate entry {tool!r} in 'allowed_tools'.")
                seen_tools.add(low_tool)

        allowed_round = entry.get("allowed_round")
        environment = entry.get("environment")
        enforcement = entry.get("enforcement")

        if enforcement is not None and not _is_non_empty_single_line(enforcement):
            errors.append(
                f"{label}: 'enforcement' must be null or a non-empty trimmed single-line string."
            )

        # Cross-field stance invariants.
        live_allowed = entry.get("live_allowed")
        if stance == "allowed":
            if live_allowed is not True:
                errors.append(
                    f"{label}: 'live_allowed' must be true when stance is 'allowed'."
                )
            if not _is_non_empty_single_line(allowed_round):
                errors.append(
                    f"{label}: 'allowed_round' must be a non-empty trimmed single-line string when stance is 'allowed'."
                )
            if not _is_non_empty_single_line(environment):
                errors.append(
                    f"{label}: 'environment' must be a non-empty trimmed single-line string when stance is 'allowed'."
                )
        elif stance == "restricted":
            if live_allowed is not False:
                errors.append(
                    f"{label}: 'live_allowed' must be false when stance is 'restricted'."
                )
            if isinstance(allowed_tools, list) and len(allowed_tools) > 0:
                errors.append(
                    f"{label}: 'allowed_tools' must be empty when stance is 'restricted'."
                )
            if allowed_round is not None:
                errors.append(
                    f"{label}: 'allowed_round' must be null when stance is 'restricted'."
                )
            if environment is not None:
                errors.append(
                    f"{label}: 'environment' must be null when stance is 'restricted'."
                )
        elif stance == "varies_by_round":
            if live_allowed is True:
                errors.append(
                    f"{label}: 'live_allowed' must not be true when stance is 'varies_by_round'."
                )
            if not _is_non_empty_single_line(allowed_round):
                errors.append(
                    f"{label}: 'allowed_round' must be a non-empty trimmed single-line string when stance is 'varies_by_round'."
                )
            if not _is_non_empty_single_line(environment):
                errors.append(
                    f"{label}: 'environment' must be a non-empty trimmed single-line string when stance is 'varies_by_round'."
                )

        summary = entry.get("summary")
        if not _is_non_empty_single_line(summary):
            errors.append(f"{label}: 'summary' must be a non-empty trimmed single-line string.")
        elif len(summary) > MAX_SUMMARY_LENGTH:
            errors.append(
                f"{label}: 'summary' exceeds {MAX_SUMMARY_LENGTH} characters ({len(summary)})."
            )

        details = entry.get("details")
        if not _is_non_empty_single_line(details):
            errors.append(f"{label}: 'details' must be a non-empty trimmed single-line string.")

        source_url = entry.get("source_url")
        url_error = validate_url(source_url)
        if url_error is not None:
            errors.append(f"{label}: 'source_url' {url_error}.")

        source_label = entry.get("source_label")
        if not _is_non_empty_single_line(source_label):
            errors.append(
                f"{label}: 'source_label' must be a non-empty trimmed single-line string."
            )
        elif "[" in source_label or "]" in source_label:
            errors.append(f"{label}: 'source_label' must not contain square brackets.")

        observed_on = entry.get("observed_on")
        parsed_date = parse_iso_date(observed_on)
        if parsed_date is None:
            errors.append(f"{label}: 'observed_on' must be a valid ISO date (YYYY-MM-DD).")
        elif parsed_date > reference_today:
            errors.append(
                f"{label}: 'observed_on' ({observed_on}) cannot be in the future (today is {reference_today.isoformat()})."
            )

    if sort_keys:
        expected_order = sorted(sort_keys, key=lambda pair: pair[0])
        if sort_keys != expected_order:
            for (actual_low, actual_name), (exp_low, exp_name) in zip(
                sort_keys, expected_order
            ):
                if actual_low != exp_low:
                    errors.append(
                        f"Companies must be sorted alphabetically by company name: found '{actual_name}' where '{exp_name}' was expected."
                    )
                    break

    return errors


def derive_last_updated(companies: list[dict[str, Any]]) -> str:
    return max(entry["observed_on"] for entry in companies)


def escape_md_cell(text: str) -> str:
    cleaned = " ".join(text.split())
    return (
        cleaned.replace("|", "\\|")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
    )


def format_company_cell(entry: dict[str, Any]) -> str:
    base = f"**{escape_md_cell(entry['company'])}**"
    if entry["scope"] != "company_wide" and entry.get("scope_note"):
        return f"{base} *({escape_md_cell(entry['scope_note'])})*"
    return base


def format_tools_env_cell(entry: dict[str, Any]) -> str:
    env = escape_md_cell(entry["environment"])
    tools = entry["allowed_tools"]
    if tools:
        tools_str = escape_md_cell(", ".join(tools))
        return f"{env}: {tools_str}"
    return env


def render_stance_svg(data: dict[str, Any]) -> str:
    """Render an 840x180 Calm-Instrument SVG breakdown card from data/policies.json."""
    companies: list[dict[str, Any]] = data["companies"]
    last_updated = derive_last_updated(companies)
    counts = {stance: 0 for stance in ALLOWED_STANCES}
    for entry in companies:
        counts[entry["stance"]] += 1
    total = len(companies)

    def pct(count: int) -> str:
        if total == 0:
            return "0.0%"
        return f"{(count / total) * 100:.1f}%"

    bar_x = 28.0
    bar_y = 78.0
    bar_w = 784.0
    bar_h = 20.0

    colors = {
        "allowed": "#0f766e",
        "varies_by_round": "#d97706",
        "restricted": "#475569",
    }

    bar_rects: list[str] = []
    dividers: list[str] = []
    cursor_x = bar_x
    non_zero_stances = [s for s in ALLOWED_STANCES if counts[s] > 0]
    for idx, stance in enumerate(non_zero_stances):
        if idx == len(non_zero_stances) - 1:
            seg_w = max(0.0, (bar_x + bar_w) - cursor_x)
        else:
            seg_w = round(bar_w * (counts[stance] / total), 2) if total else 0.0
        bar_rects.append(
            f'    <rect x="{cursor_x:.2f}" y="{bar_y:.0f}" width="{seg_w:.2f}" '
            f'height="{bar_h:.0f}" fill="{colors[stance]}"/>'
        )
        if idx > 0:
            dividers.append(
                f'    <rect x="{cursor_x - 0.75:.2f}" y="{bar_y:.0f}" width="1.5" '
                f'height="{bar_h:.0f}" fill="#f8fafc"/>'
            )
        cursor_x += seg_w

    columns = [
        (
            28,
            colors["allowed"],
            "Allowed",
            f"{counts['allowed']} ({pct(counts['allowed'])})",
            "Live coding permitted",
        ),
        (
            292,
            colors["varies_by_round"],
            "Varies by round",
            f"{counts['varies_by_round']} ({pct(counts['varies_by_round'])})",
            "Designated rounds or tracks",
        ),
        (
            560,
            colors["restricted"],
            "Restricted",
            f"{counts['restricted']} ({pct(counts['restricted'])})",
            "Prohibited unless authorized",
        ),
    ]

    legend_lines: list[str] = []
    for col_x, color, label, stat, caption in columns:
        dot_cx = col_x + 5
        text_x = col_x + 17
        legend_lines.extend(
            [
                f'  <circle cx="{dot_cx}" cy="126" r="5" fill="{color}"/>',
                f'  <text x="{text_x}" y="130" class="legend-label">{xml_escape(label)}</text>',
                f'  <text x="{text_x}" y="149" class="legend-stat">{xml_escape(stat)}</text>',
                f'  <text x="{text_x}" y="165" class="legend-sub">{xml_escape(caption)}</text>',
            ]
        )

    title_text = xml_escape(f"{total} primary-sourced tech companies")
    verified_text = xml_escape(f"Verified {last_updated}")

    svg_lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="840" height="180" viewBox="0 0 840 180" role="img" '
        f'aria-label="Tech interview AI policy stance breakdown across {total} verified companies">',
        f"  <title>Tech Interview AI Policies: {counts['allowed']} Allowed, {counts['varies_by_round']} Varies by round, {counts['restricted']} Restricted (Verified {xml_escape(last_updated)})</title>",
        "  <defs>",
        '    <clipPath id="stance-bar-clip">',
        '      <rect x="28" y="78" width="784" height="20" rx="6" ry="6"/>',
        "    </clipPath>",
        "    <style>",
        '      text { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }',
        "      .title { font-size: 18px; font-weight: 600; fill: #0f172a; font-variant-numeric: tabular-nums; }",
        "      .subtitle { font-size: 12.5px; font-weight: 400; fill: #475569; }",
        "      .meta { font-size: 12px; font-weight: 500; fill: #334155; font-variant-numeric: tabular-nums; }",
        "      .meta-muted { font-size: 11.5px; font-weight: 400; fill: #64748b; }",
        "      .legend-label { font-size: 13px; font-weight: 600; fill: #0f172a; }",
        "      .legend-stat { font-size: 13px; font-weight: 600; fill: #334155; font-variant-numeric: tabular-nums; }",
        "      .legend-sub { font-size: 11px; font-weight: 400; fill: #64748b; }",
        "    </style>",
        "  </defs>",
        '  <rect x="0.5" y="0.5" width="839" height="179" rx="10" ry="10" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1"/>',
        f'  <text x="28" y="37" class="title">{title_text}</text>',
        '  <text x="28" y="57" class="subtitle">AI tool stances in technical interviews — official employer sources only</text>',
        f'  <text x="812" y="37" text-anchor="end" class="meta">{verified_text}</text>',
        '  <text x="812" y="57" text-anchor="end" class="meta-muted">CC0-1.0 · normalform.io/companies/ai-policies</text>',
        '  <g clip-path="url(#stance-bar-clip)">',
        '    <rect x="28" y="78" width="784" height="20" fill="#e2e8f0"/>',
        *bar_rects,
        *dividers,
        "  </g>",
        *legend_lines,
        "</svg>",
        "",
    ]
    return "\n".join(svg_lines)


def render_readme(data: dict[str, Any]) -> str:
    companies: list[dict[str, Any]] = data["companies"]
    last_updated = derive_last_updated(companies)

    counts = {stance: 0 for stance in ALLOWED_STANCES}
    by_stance: dict[str, list[dict[str, Any]]] = {stance: [] for stance in ALLOWED_STANCES}
    for entry in companies:
        stance = entry["stance"]
        counts[stance] += 1
        by_stance[stance].append(entry)

    total = len(companies)
    raw_json_url = f"{RAW_DATA_BASE_URL}/policies.json"
    raw_csv_url = f"{RAW_DATA_BASE_URL}/policies.csv"

    lines: list[str] = [
        "# Tech Interview AI Policies",
        "",
        "Primary-sourced registry of official company policies on AI tools (Cursor, Claude Code, GitHub Copilot, ChatGPT) in technical interviews, coding assessments, and preparation.",
        "",
        f"[![Dataset License: CC0-1.0](https://img.shields.io/badge/dataset-CC0--1.0-0f766e.svg?style=flat)](LICENSE) [![Weekly Link Check](https://github.com/normalformhq/tech-interview-ai-policies/actions/workflows/check-links.yml/badge.svg)](https://github.com/normalformhq/tech-interview-ai-policies/actions/workflows/check-links.yml) [![Companies Tracked](https://img.shields.io/badge/companies-{total}%20verified-334155.svg?style=flat)](#all-verified-companies)",
        "",
        f"> Maintained by [NormalForm](https://www.normalform.io). Filter by stance, search by tool, and browse full company interview loop breakdowns on the live interactive tracker: **[normalform.io/companies/ai-policies]({TRACKER_URL})**.",
        "",
        "[Summary](#summary) · [Where AI Is Permitted](#where-ai-is-permitted) · [All Verified Companies](#all-verified-companies) · [Recruiter Email Template](#ask-your-recruiter-before-the-loop-copy-paste-template) · [Raw Dataset](#use-the-raw-dataset-json--csv) · [Methodology](#methodology-and-primary-source-policy) · [Contribute](#how-to-submit-an-update-or-correction)",
        "",
        "## Summary",
        "",
        f"![Tech interview AI policy stance breakdown across {total} verified companies](.github/assets/stance-breakdown.svg)",
        "",
        "| Stance | Companies | Meaning |",
        "| --- | ---: | --- |",
    ]

    for stance in ALLOWED_STANCES:
        lines.append(
            f"| {STANCE_SUMMARY_LABELS[stance]} | {counts[stance]} | {STANCE_MEANINGS[stance]} |"
        )
    lines.append(
        f"| **Total verified** | **{total}** | Latest verification date: `{last_updated}` ([JSON](data/policies.json) · [CSV](data/policies.csv)) |"
    )

    ai_enabled_entries = by_stance["allowed"] + by_stance["varies_by_round"]
    lines.extend(
        [
            "",
            "## Where AI Is Permitted",
            "",
            f"Companies that allow AI in live coding rounds ({counts['allowed']}) appear first, followed by companies where AI is permitted in designated rounds, assessments, or tracks ({counts['varies_by_round']}).",
            "",
            "| Company | Where AI Is Allowed | Tools / Environment | Source |",
            "| --- | --- | --- | --- |",
        ]
    )

    for entry in ai_enabled_entries:
        company_cell = format_company_cell(entry)
        round_cell = escape_md_cell(entry["allowed_round"])
        tools_env_cell = format_tools_env_cell(entry)
        source_cell = f"[{escape_md_cell(entry['source_label'])}]({entry['source_url']})"
        lines.append(
            f"| {company_cell} | {round_cell} | {tools_env_cell} | {source_cell} |"
        )

    lines.extend(
        [
            "",
            "## All Verified Companies",
            "",
            "| Company | Stance | Policy & Exceptions | Source | Verified |",
            "| --- | --- | --- | --- | --- |",
        ]
    )

    for entry in companies:
        company_cell = format_company_cell(entry)
        live_cell = STANCE_TABLE_LABELS[entry["stance"]]
        summary_cell = escape_md_cell(entry["summary"])
        source_cell = f"[{escape_md_cell(entry['source_label'])}]({entry['source_url']})"
        verified_cell = entry["observed_on"]
        lines.append(
            f"| {company_cell} | {live_cell} | {summary_cell} | {source_cell} | {verified_cell} |"
        )

    blocked_list = ", ".join(f"`{domain}`" for domain in BLOCKED_DOMAINS)
    lines.extend(
        [
            "",
            "## Ask Your Recruiter Before the Loop (Copy-Paste Template)",
            "",
            "Policies vary by team, level, and interview stage. Send this before your loop so you know what to enable or disable before screen-sharing:",
            "",
            "```text",
            "Subject: Quick question on IDE and AI tool guidelines before my upcoming loop",
            "",
            "Hi [Recruiter Name], before my upcoming technical interviews, could you confirm which rounds permit AI coding tools (such as Cursor, GitHub Copilot, Claude Code, or a built-in assessment assistant) and which rounds should be completed without AI?",
            "For any unassisted rounds, should I disable inline editor autocomplete in advance, and are official language docs allowed during the session?",
            "Finally, will any stage use browser proctoring or AI call recording/note-taking?",
            "```",
            "",
            "### Quick Pre-Loop Checklist",
            "",
            "- **Confirm round-by-round rules.** Online assessments, live coding, debugging, take-homes, and system design often carry different rules at the same company.",
            "- **Clarify BYO IDE vs. built-in assistant.** Ask whether you will work in your own editor with coding agents or inside a platform-provided assistant (such as CoderPad or HackerRank).",
            "- **Disable inline autocomplete before unassisted rounds.** Turn off Cursor Tab, GitHub Copilot, and IDE inline completions before screen-sharing so stray suggestions do not trigger a policy flag.",
            "- **Verify docs and search rules.** Ask whether official language documentation is permitted during unassisted rounds and whether you should announce lookups first.",
            "- **Check proctoring and recording.** Confirm whether assessments use browser proctoring or AI call notetakers (such as BrightHire) and whether opt-out is available.",
            "",
            "## Use the Raw Dataset (`JSON` / `CSV`)",
            "",
            "Both machine-readable files are public domain (`CC0-1.0`) and served directly from `main` for researchers, journalists, and job boards.",
            "",
            "**Filter AI-enabled companies with `curl` + `jq`:**",
            "",
            "```bash",
            f"curl -sL {raw_json_url} | jq -r '.companies[] | select(.stance != \"restricted\") | [.company, .stance, .allowed_round] | @tsv'",
            "```",
            "",
            "**Load directly into Python with `pandas`:**",
            "",
            "```python",
            "import pandas as pd",
            f'df = pd.read_csv("{raw_csv_url}")',
            'print(df["stance"].value_counts())',
            "```",
            "",
            "## Methodology and Primary-Source Policy",
            "",
            f"- **Primary sources only.** Every entry cites an official employer careers page, engineering blog, ATS job posting, or recruiting-hosted candidate guide over `https://`. Third-party forums, social threads, prep sites, and aggregators ({blocked_list}) fail CI validation.",
            "- **Stance definitions.** `Allowed` means official guidance permits AI tools during live coding rounds. `Varies` (`varies_by_round`) means AI tools are permitted in designated rounds, assessments, or tracks and restricted elsewhere. `Restricted` means live interviews and assessments prohibit AI tools unless explicitly authorized.",
            "- **Scope tags.** Entries without a parenthetical scope tag reflect company-wide or general engineering hiring guidance. Entries sourced from a role-specific posting or track-specific guide carry an inline tag (such as `Forward deployed engineer, SQL` or `Data science`).",
            "- **Single source of truth.** The structured dataset lives in [`data/policies.json`](data/policies.json), including full policy `details`, `prep_allowed`, and `enforcement` metadata. `README.md`, [`data/policies.csv`](data/policies.csv), and [`.github/assets/stance-breakdown.svg`](.github/assets/stance-breakdown.svg) are generated deterministically by [`scripts/validate_and_render.py`](scripts/validate_and_render.py).",
            "- **Verification dates.** `Verified` shows the `observed_on` date (`YYYY-MM-DD`) when the linked source was last checked, backed by a weekly automated link-rot check ([`scripts/check_links.py`](scripts/check_links.py)). Interview formats vary by role, level, and location, so confirm current rules with your recruiter before interviewing.",
            "",
            "## How to Submit an Update or Correction",
            "",
            "1. **Pull request:** Edit [`data/policies.json`](data/policies.json), keep `companies` sorted alphabetically, and run `python3 scripts/validate_and_render.py` to regenerate `README.md`, `data/policies.csv`, and `.github/assets/stance-breakdown.svg`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for field rules.",
            f"2. **Issue form:** Go to **Issues -> New Issue** (or open [the issue chooser]({ISSUES_NEW_URL})) to submit a policy update or report a broken link or factual correction.",
            "",
            "## License",
            "",
            "- **Dataset & documentation** (`data/policies.json`, `data/policies.csv`, `README.md`, `CONTRIBUTING.md`, `.github/assets/stance-breakdown.svg`): Public domain under **CC0 1.0 Universal** — see [`LICENSE`](LICENSE).",
            "- **Scripts, tests, and automation** (`scripts/`, `tests/`, `.github/workflows/`): **MIT License** — see [`scripts/LICENSE`](scripts/LICENSE).",
            "",
        ]
    )

    return "\n".join(lines)


def _format_csv_bool(value: bool | None) -> str:
    if value is True:
        return "true"
    if value is False:
        return "false"
    return ""


def render_csv(data: dict[str, Any]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(
        buf,
        fieldnames=list(CSV_COLUMNS),
        lineterminator="\n",
    )
    writer.writeheader()
    for entry in data["companies"]:
        writer.writerow(
            {
                "company_id": entry["company_id"],
                "company": entry["company"],
                "scope": entry["scope"],
                "scope_note": entry["scope_note"] or "",
                "stance": entry["stance"],
                "live_allowed": _format_csv_bool(entry["live_allowed"]),
                "prep_allowed": _format_csv_bool(entry["prep_allowed"]),
                "allowed_tools": "; ".join(entry["allowed_tools"]),
                "allowed_round": entry["allowed_round"] or "",
                "environment": entry["environment"] or "",
                "enforcement": entry["enforcement"] or "",
                "summary": entry["summary"],
                "details": entry["details"],
                "source_url": entry["source_url"],
                "source_label": entry["source_label"],
                "observed_on": entry["observed_on"],
            }
        )
    return buf.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate data/policies.json and render README.md and data/policies.csv."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate data/policies.json and fail if README.md or data/policies.csv is missing or out of sync.",
    )
    args = parser.parse_args(argv)

    if not DATA_PATH.exists():
        print(f"ERROR: {DATA_PATH} does not exist.", file=sys.stderr)
        return 1

    try:
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {DATA_PATH}: {exc}", file=sys.stderr)
        return 1

    errors = validate_data(data)
    if errors:
        print(f"Validation failed with {len(errors)} error(s):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    rendered_readme = render_readme(data)
    rendered_csv = render_csv(data)
    rendered_svg = render_stance_svg(data)
    last_updated = derive_last_updated(data["companies"])

    if args.check:
        out_of_sync: list[str] = []
        for path, expected in (
            (README_PATH, rendered_readme),
            (CSV_PATH, rendered_csv),
            (SVG_PATH, rendered_svg),
        ):
            if not path.exists():
                out_of_sync.append(f"{path.relative_to(REPO_ROOT)} does not exist")
            elif path.read_text(encoding="utf-8") != expected:
                out_of_sync.append(
                    f"{path.relative_to(REPO_ROOT)} is out of sync with data/policies.json"
                )
        if out_of_sync:
            for msg in out_of_sync:
                print(
                    f"ERROR: {msg}. Run 'python3 scripts/validate_and_render.py'.",
                    file=sys.stderr,
                )
            return 1
        print(
            f"OK: validated {len(data['companies'])} companies (last_updated={last_updated}) and confirmed README.md, data/policies.csv, and .github/assets/stance-breakdown.svg are up to date."
        )
        return 0

    README_PATH.write_text(rendered_readme, encoding="utf-8")
    CSV_PATH.write_text(rendered_csv, encoding="utf-8")
    SVG_PATH.parent.mkdir(parents=True, exist_ok=True)
    SVG_PATH.write_text(rendered_svg, encoding="utf-8")
    print(
        f"Rendered {README_PATH.name}, {CSV_PATH.relative_to(REPO_ROOT)}, and {SVG_PATH.relative_to(REPO_ROOT)} from {DATA_PATH.relative_to(REPO_ROOT)} ({len(data['companies'])} companies, last_updated={last_updated})."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
