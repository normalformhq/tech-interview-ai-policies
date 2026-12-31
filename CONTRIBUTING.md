# Contributing

This repository tracks official company policies on AI tool usage in software engineering interviews. Every change must be backed by a verifiable primary source.

## Primary-Source Requirement

Accepted sources:
- Official company careers pages, hiring FAQs, and candidate handbooks (including official PDFs)
- Official company engineering or recruiting blogs
- Official ATS job postings or recruiting-hosted candidate prep guides

Rejected sources:
- Forum posts, social threads, prep sites, and crowd-sourced aggregators (`teamblind.com`, `glassdoor.com`, `levels.fyi`, `reddit.com`, `leetcode.com`, `1point3acres.com`, `quora.com`, `medium.com`, `x.com`, `twitter.com`, `news.ycombinator.com`, `youtube.com`, `substack.com`, `interviewquery.com`, `tryexponent.com`, `prepfully.com`, `igotanoffer.com`, `interviewing.io`)
- Unverified candidate anecdotes, private emails without a public employer link, or secondhand summaries

CI validation rejects blocked third-party domains automatically, and a weekly link-rot workflow (`scripts/check_links.py`) checks primary-source URLs without blocking contributor pull requests.

## Editing `data/policies.json`

`data/policies.json` is the single source of truth. Never edit `README.md`, `data/policies.csv`, or `.github/assets/stance-breakdown.svg` by hand. The latest verification date is derived automatically from the newest `observed_on` value.

Each object in `companies` requires these fields:

| Field | Type | Rules |
| --- | --- | --- |
| `company_id` | string | Unique lowercase kebab-case slug (for example, `jane-street`) |
| `company` | string | Official display name |
| `scope` | string | One of `company_wide`, `role_specific`, or `track_specific` |
| `scope_note` | string or `null` | `null` for `company_wide`; short inline label (max 40 chars, e.g. `Forward deployed engineer, SQL`) otherwise |
| `stance` | string | One of `allowed`, `varies_by_round`, or `restricted` |
| `live_allowed` | boolean or `null` | `true` for `allowed`, `false` for `restricted`, `false` or `null` for `varies_by_round` |
| `prep_allowed` | boolean or `null` | `true` if prep use is explicitly allowed, `false` if prohibited, `null` if not stated |
| `allowed_tools` | string[] | Tools explicitly permitted in evaluated rounds or assessments (never prep-only; must be `[]` when `restricted`) |
| `allowed_round` | string or `null` | Which rounds or tracks allow AI (`null` when `restricted`, required otherwise) |
| `environment` | string or `null` | Tooling setup such as `BYO IDE + coding agents` or `Built-in platform assistant` (`null` when `restricted`, required otherwise) |
| `enforcement` | string or `null` | Short proctoring or consequence note if stated by the source (otherwise `null`) |
| `summary` | string | Concise single-line factual summary (max 165 chars) front-loading live-coding rules and exceptions |
| `details` | string | Fuller single-line context from the official source (prep rules, proctoring details, nuance) |
| `source_url` | string | Direct `https://` URL to the official primary source (no whitespace or `(`, `)`, `|`, `<`, `>`) |
| `source_label` | string | Short, factual title for the source page (no square brackets) |
| `observed_on` | string | ISO date (`YYYY-MM-DD`) when the primary source was verified (cannot be in the future) |

Keep the `companies` array sorted alphabetically by `company`.

## Local Workflow

1. Edit `data/policies.json`.
2. Regenerate `README.md`, `data/policies.csv`, and `.github/assets/stance-breakdown.svg`:

```bash
python3 scripts/validate_and_render.py
```

3. Run validation and unit tests:

```bash
python3 scripts/validate_and_render.py --check
python3 -m unittest discover -s tests -v
```

4. Open a pull request describing what changed and linking the official source.

## Submitting Without a Pull Request

If you prefer not to edit JSON locally, go to **Issues -> New Issue** (or open [the issue chooser](https://github.com/normalformhq/tech-interview-ai-policies/issues/new/choose)) to submit a policy update or report a broken link or factual correction.
