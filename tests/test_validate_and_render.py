"""Unit tests for scripts/validate_and_render.py (Python stdlib only)."""

from __future__ import annotations

import contextlib
import copy
import csv
import datetime
import io
import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from unittest import mock

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import validate_and_render as vr  # noqa: E402

FIXED_TODAY = datetime.date(2026, 12, 13)


def make_entry(**overrides: object) -> dict[str, object]:
    base: dict[str, object] = {
        "company_id": "acme",
        "company": "Acme",
        "scope": "company_wide",
        "scope_note": None,
        "stance": "restricted",
        "live_allowed": False,
        "prep_allowed": True,
        "allowed_tools": [],
        "allowed_round": None,
        "environment": None,
        "enforcement": "Disqualification",
        "summary": "No AI tools during coding assessments or live interviews; prep allowed.",
        "details": "Acme permits AI for interview preparation but prohibits AI tools in all evaluated stages.",
        "source_url": "https://careers.acme.example/ai-policy",
        "source_label": "Acme AI Policy",
        "observed_on": "2026-12-01",
    }
    base.update(overrides)
    return base


def make_dataset(*entries: dict[str, object]) -> dict[str, object]:
    return {
        "schema_version": "2.0.0",
        "companies": list(entries) if entries else [make_entry()],
    }


class ValidateDataTests(unittest.TestCase):
    def test_repo_policies_json_is_valid(self) -> None:
        data = json.loads(vr.DATA_PATH.read_text(encoding="utf-8"))
        errors = vr.validate_data(data)
        self.assertEqual(errors, [])

    def test_rejects_manual_top_level_last_updated(self) -> None:
        data = make_dataset()
        data["last_updated"] = "2026-12-01"
        errors = vr.validate_data(data, today=FIXED_TODAY)
        self.assertTrue(any("Unexpected top-level keys: last_updated" in e for e in errors))

    def test_stance_allowed_requires_live_allowed_true_and_round_env(self) -> None:
        bad = make_dataset(
            make_entry(
                stance="allowed",
                live_allowed=False,
                allowed_round=None,
                environment=None,
            )
        )
        errors = vr.validate_data(bad, today=FIXED_TODAY)
        self.assertTrue(any("'live_allowed' must be true" in e for e in errors))
        self.assertTrue(any("'allowed_round' must be a non-empty" in e for e in errors))
        self.assertTrue(any("'environment' must be a non-empty" in e for e in errors))

        good = make_dataset(
            make_entry(
                stance="allowed",
                live_allowed=True,
                allowed_round="Live backend round",
                environment="BYO IDE + coding agents",
            )
        )
        self.assertEqual(vr.validate_data(good, today=FIXED_TODAY), [])

    def test_stance_restricted_requires_live_false_and_empty_tools(self) -> None:
        bad = make_dataset(
            make_entry(
                stance="restricted",
                live_allowed=None,
                allowed_tools=["Claude"],
                allowed_round="Take-home",
                environment="BYO",
            )
        )
        errors = vr.validate_data(bad, today=FIXED_TODAY)
        self.assertTrue(any("'live_allowed' must be false" in e for e in errors))
        self.assertTrue(any("'allowed_tools' must be empty" in e for e in errors))
        self.assertTrue(any("'allowed_round' must be null" in e for e in errors))
        self.assertTrue(any("'environment' must be null" in e for e in errors))

    def test_stance_varies_by_round_rejects_live_allowed_true(self) -> None:
        bad = make_dataset(
            make_entry(
                stance="varies_by_round",
                live_allowed=True,
                allowed_round="Designated round",
                environment="Built-in assistant",
            )
        )
        errors = vr.validate_data(bad, today=FIXED_TODAY)
        self.assertTrue(any("'live_allowed' must not be true" in e for e in errors))

        good_false = make_dataset(
            make_entry(
                stance="varies_by_round",
                live_allowed=False,
                allowed_round="Take-home only",
                environment="Take-home only",
            )
        )
        self.assertEqual(vr.validate_data(good_false, today=FIXED_TODAY), [])

        good_null = make_dataset(
            make_entry(
                stance="varies_by_round",
                live_allowed=None,
                allowed_round="Designated round",
                environment="Built-in assistant",
            )
        )
        self.assertEqual(vr.validate_data(good_null, today=FIXED_TODAY), [])

    def test_scope_and_scope_note_invariants(self) -> None:
        bad_wide = make_dataset(make_entry(scope="company_wide", scope_note="Extra"))
        errors = vr.validate_data(bad_wide, today=FIXED_TODAY)
        self.assertTrue(any("'scope_note' must be null" in e for e in errors))

        bad_role = make_dataset(make_entry(scope="role_specific", scope_note=None))
        errors = vr.validate_data(bad_role, today=FIXED_TODAY)
        self.assertTrue(any("'scope_note' must be a non-empty" in e for e in errors))

        good_track = make_dataset(
            make_entry(scope="track_specific", scope_note="Data Science screen")
        )
        self.assertEqual(vr.validate_data(good_track, today=FIXED_TODAY), [])

    def test_summary_length_cap(self) -> None:
        exact_165 = "x" * vr.MAX_SUMMARY_LENGTH
        too_long = "x" * (vr.MAX_SUMMARY_LENGTH + 1)

        self.assertEqual(
            vr.validate_data(make_dataset(make_entry(summary=exact_165)), today=FIXED_TODAY),
            [],
        )
        errors = vr.validate_data(
            make_dataset(make_entry(summary=too_long)), today=FIXED_TODAY
        )
        self.assertTrue(any("exceeds 165 characters" in e for e in errors))

    def test_future_observed_on_rejected(self) -> None:
        future = make_dataset(make_entry(observed_on="2026-12-14"))
        errors = vr.validate_data(future, today=FIXED_TODAY)
        self.assertTrue(any("cannot be in the future" in e for e in errors))

        same_day = make_dataset(make_entry(observed_on="2026-12-13"))
        self.assertEqual(vr.validate_data(same_day, today=FIXED_TODAY), [])

    def test_url_safety_and_blocked_domains(self) -> None:
        bad_urls = [
            "http://careers.acme.example/ai",
            "https://careers.acme.example/ai (copy)",
            "https://careers.acme.example/ai|policy",
            "https://careers.acme.example/ai<tag>",
            "https://careers.acme.example/ai >policy",
            "https://careers.acme.example/ai policy",
        ]
        for url in bad_urls:
            self.assertIsNotNone(vr.validate_url(url), f"Expected failure for {url}")

        for domain in vr.BLOCKED_DOMAINS:
            self.assertIsNotNone(
                vr.validate_url(f"https://{domain}/post/123"),
                f"Expected blocked domain failure for {domain}",
            )
            self.assertIsNotNone(
                vr.validate_url(f"https://www.{domain}/post/123"),
                f"Expected subdomain block failure for www.{domain}",
            )

    def test_alphabetical_sorting_enforced(self) -> None:
        unsorted = make_dataset(
            make_entry(company_id="zeta", company="Zeta"),
            make_entry(company_id="alpha", company="Alpha"),
        )
        errors = vr.validate_data(unsorted, today=FIXED_TODAY)
        self.assertTrue(any("sorted alphabetically" in e for e in errors))


class RenderTests(unittest.TestCase):
    def test_escape_md_cell_escapes_pipes_and_angle_brackets(self) -> None:
        self.assertEqual(
            vr.escape_md_cell("A | B <script> > C"),
            "A \\| B &lt;script&gt; &gt; C",
        )

    def test_derive_last_updated_uses_max_observed_on(self) -> None:
        data = make_dataset(
            make_entry(company_id="alpha", company="Alpha", observed_on="2026-11-10"),
            make_entry(company_id="beta", company="Beta", observed_on="2026-12-09"),
        )
        self.assertEqual(vr.derive_last_updated(data["companies"]), "2026-12-09")
        rendered = vr.render_readme(data)
        self.assertIn("Latest verification date: `2026-12-09`", rendered)

    def test_render_readme_escapes_cells_and_includes_scope_tags(self) -> None:
        data = make_dataset(
            make_entry(
                company_id="clickhouse",
                company="ClickHouse",
                scope="role_specific",
                scope_note="FDE/TAM SQL only",
                summary="Use < 1 tool | none allowed.",
            )
        )
        rendered = vr.render_readme(data)
        self.assertIn("**ClickHouse** *(FDE/TAM SQL only)*", rendered)
        self.assertIn("Use &lt; 1 tool \\| none allowed.", rendered)
        self.assertIn(vr.ISSUES_NEW_URL, rendered)
        self.assertIn("https://github.com/normalformhq/", vr.ISSUES_NEW_URL)
        self.assertEqual(rendered.count("Maintained by [NormalForm]"), 1)
        self.assertLess(
            rendered.index("> Maintained by [NormalForm]"),
            rendered.index("[Summary](#summary)"),
        )
        self.assertIn(".github/assets/stance-breakdown.svg", rendered)
        self.assertIn("https://www.normalform.io/companies/ai-policies", rendered)
        self.assertIn("Ask Your Recruiter Before the Loop (Copy-Paste Template)", rendered)
        self.assertIn(
            "https://raw.githubusercontent.com/normalformhq/tech-interview-ai-policies/main/data/policies.json",
            rendered,
        )
        self.assertIn(
            "https://raw.githubusercontent.com/normalformhq/tech-interview-ai-policies/main/data/policies.csv",
            rendered,
        )
        self.assertIn("[`scripts/LICENSE`](scripts/LICENSE)", rendered)

    def test_render_stance_svg_is_valid_xml_with_exact_counts(self) -> None:
        data = make_dataset(
            make_entry(
                company_id="alpha",
                company="Alpha",
                stance="allowed",
                live_allowed=True,
                allowed_round="Live coding",
                environment="BYO IDE",
                observed_on="2026-12-10",
            ),
            make_entry(
                company_id="beta",
                company="Beta",
                stance="varies_by_round",
                live_allowed=None,
                allowed_round="Take-home",
                environment="BYO IDE",
                observed_on="2026-12-12",
            ),
            make_entry(
                company_id="gamma",
                company="Gamma",
                stance="restricted",
                live_allowed=False,
                observed_on="2026-12-11",
            ),
            make_entry(
                company_id="delta",
                company="Delta",
                stance="restricted",
                live_allowed=False,
                observed_on="2026-12-11",
            ),
        )
        svg_text = vr.render_stance_svg(data)
        root = ET.fromstring(svg_text)
        self.assertEqual(root.attrib["width"], "840")
        self.assertEqual(root.attrib["height"], "180")
        self.assertIn("4 primary-sourced tech companies", svg_text)
        self.assertIn("Verified 2026-12-12", svg_text)
        self.assertIn("1 (25.0%)", svg_text)
        self.assertIn("2 (50.0%)", svg_text)

    def test_render_csv_round_trip(self) -> None:
        data = make_dataset(
            make_entry(
                company_id="doordash",
                company="DoorDash",
                stance="varies_by_round",
                live_allowed=None,
                prep_allowed=True,
                allowed_tools=["Cursor", "Claude Code"],
                allowed_round="60-min working session",
                environment="BYO IDE + coding agents",
            )
        )
        csv_text = vr.render_csv(data)
        rows = list(csv.DictReader(io.StringIO(csv_text)))
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(row["company_id"], "doordash")
        self.assertEqual(row["live_allowed"], "")
        self.assertEqual(row["prep_allowed"], "true")
        self.assertEqual(row["allowed_tools"], "Cursor; Claude Code")
        self.assertEqual(row["environment"], "BYO IDE + coding agents")

    def test_cli_check_detects_out_of_sync_readme_and_csv(self) -> None:
        data = make_dataset()
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data_dir = root / "data"
            data_dir.mkdir()
            data_path = data_dir / "policies.json"
            csv_path = data_dir / "policies.csv"
            readme_path = root / "README.md"
            svg_path = root / ".github" / "assets" / "stance-breakdown.svg"
            data_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

            with (
                mock.patch.object(vr, "REPO_ROOT", root),
                mock.patch.object(vr, "DATA_PATH", data_path),
                mock.patch.object(vr, "CSV_PATH", csv_path),
                mock.patch.object(vr, "README_PATH", readme_path),
                mock.patch.object(vr, "SVG_PATH", svg_path),
                contextlib.redirect_stdout(io.StringIO()),
                contextlib.redirect_stderr(io.StringIO()),
            ):
                # Missing outputs fail --check.
                self.assertEqual(vr.main(["--check"]), 1)

                # Generating outputs makes --check pass.
                self.assertEqual(vr.main([]), 0)
                self.assertEqual(vr.main(["--check"]), 0)

                # Modifying CSV causes --check to fail.
                csv_path.write_text("stale\n", encoding="utf-8")
                self.assertEqual(vr.main(["--check"]), 1)

                # Regenerate and mutate README -> fails --check.
                self.assertEqual(vr.main([]), 0)
                readme_path.write_text("stale\n", encoding="utf-8")
                self.assertEqual(vr.main(["--check"]), 1)

                # Regenerate and mutate SVG -> fails --check.
                self.assertEqual(vr.main([]), 0)
                svg_path.write_text("stale\n", encoding="utf-8")
                self.assertEqual(vr.main(["--check"]), 1)

                # Deep copy sanity check: repo dataset stays intact.
                copied = copy.deepcopy(data)
                self.assertEqual(len(copied["companies"]), 1)


if __name__ == "__main__":
    unittest.main()
