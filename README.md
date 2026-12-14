# Tech Interview AI Policies

Primary-source tracker of official company policies on AI tool usage during software engineering interviews, technical assessments, and preparation. Every entry cites an official employer careers page, engineering blog, ATS job posting, or candidate handbook rather than forum posts or rumors.

> Maintained by [NormalForm](https://www.normalform.io). Want interactive search, stance filters, and full company interview loop breakdowns? Browse [normalform.io/companies/ai-policies](https://www.normalform.io/companies/ai-policies).

[Summary](#summary) · [Where AI Is Permitted](#where-ai-is-permitted) · [All Verified Companies](#all-verified-companies) · [Before Your Loop](#before-your-loop-questions-to-ask-your-recruiter) · [Methodology](#methodology-and-primary-source-policy) · [Contribute](#how-to-submit-an-update-or-correction)

## Summary

| Stance | Companies | Meaning |
| --- | ---: | --- |
| Allowed | 3 | Official policy permits AI tools in live coding rounds |
| Varies by round | 16 | AI tools are permitted in specific rounds, assessments, or tracks and restricted elsewhere |
| Restricted | 23 | Live interviews and assessments prohibit AI tools unless explicitly authorized |
| **Total verified** | **42** | Latest verification date: `2026-12-13` ([JSON](data/policies.json) · [CSV](data/policies.csv)) |

## Where AI Is Permitted

Companies that allow AI in live coding rounds (3) appear first, followed by companies where AI is permitted in designated rounds, assessments, or tracks (16).

| Company | Where AI Is Allowed | Tools / Environment | Source |
| --- | --- | --- | --- |
| **Canva** | AI-assisted coding interviews (backend, frontend, ML) | BYO tools: Cursor, GitHub Copilot, Claude | [Canva Engineering Blog](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) |
| **Coinbase** | Live frontend & repo-based backend rounds | BYO IDE / AI tools (unspecified) | [Coinbase Engineering Blog](https://www.coinbase.com/en-gb/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding) |
| **Vercel** *(Fullstack SWE)* | Fullstack Coding Challenge | BYO machine + any preferred tools (screen-shared) | [Vercel Engineering Prep Guide](https://v0-eng-prep-guide.vercel.app/) |
| **Amazon** | Online coding assessment | Built-in platform assistant: Amazon interactive coding assistant | [About Amazon Hiring Update](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon) |
| **Anthropic** | Performance-engineering take-home (when explicitly authorized) | Take-home only; no AI in live interviews | [Anthropic Candidate AI Guidance](https://www.anthropic.com/candidate-ai-guidance) |
| **Block (incl. Square)** | Authorized take-homes & role-specific AI assessments | Specified per role or assignment | [Block AI Hiring Principles](https://block.xyz/careers/our-ai-hiring-principles) |
| **Databricks** | Select AI/GenAI engineering tracks | Designated AI/GenAI track (unspecified) | [Databricks Interview Prep](https://www.databricks.com/company/careers/interview-prep) |
| **Datadog** | Designated AI-assisted coding rounds (select eng roles) | Designated AI-assisted round: Claude | [Datadog Candidate AI Guidelines](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/) |
| **DoorDash** | 60-min AI-assisted SWE working session | BYO IDE + coding agents: Cursor, Claude Code, Codex | [DoorDash Careers Blog](https://careersatdoordash.com/blog/doordash-is-rebuilding-its-engineering-interviews-around-ai/) |
| **Goldman Sachs** | 45-min HackerRank Software Diagnostics challenge | Built-in platform assistant: built-in limited AI assistant (syntax/UI/clarity) | [Goldman Sachs HackerRank Guide](https://www.goldmansachs.com/careers/blog/guide-to-hackerrank) |
| **Instacart** | Senior SWE Karat Next Gen interview | Designated round (Karat Next Gen) | [Instacart AI Usage Guide](https://www.instacart.careers/ai-usage-guide) |
| **Intuit** | AI proficiency rounds (Assess for Awesome loops) | Designated AI proficiency round | [Intuit Careers Hiring Process](https://www.intuit.com/careers/hiring-process/) |
| **Jane Street** | Select 2026+ campus onsite pilot rounds | Pilot track (advance notice) | [Jane Street Tech Blog](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) |
| **Meta** | Selected role/level live coding rounds | Built-in platform assistant: Meta-provided CoderPad assistant | [Meta Careers Hiring Process](https://www.metacareers.com/hiring-process/) |
| **Notion** *(Fullstack SWE)* | AI-enabled Fullstack coding interview | BYO IDE + coding agents: Cursor, GitHub Copilot, Claude Code | [Notion AI-Enabled Coding Guide](https://notion.notion.site/AI-Enabled-Coding-Interview-Fullstack-2e6efdeead058042a444c8bac3dba130) |
| **OpenAI** | Agentic coding pilot & designated team formats | Pilot / team-specified format | [OpenAI Interview Guide](https://openai.com/interview-guide/) |
| **Perplexity** | Agentic Coding & Spike Round | BYO IDE + frontier agents: Claude Code, Codex CLI, Cursor, Perplexity | [Perplexity Spike Round Instructions](https://interviewresources.perplexity.ai/spike-round/instructions/) |
| **Pinterest** | Designated assignments & live screen sections | Designated sections/assignments (unspecified) | [Pinterest AI in Hiring Philosophy](https://www.pinterestcareers.com/candidate-hub/our-philosophy-on-ai-in-hiring/) |
| **Snap** | SWE AI Assisted Coding round (Backend, Mobile, Full Stack, ML Infra) | Dedicated AI-assisted round (unspecified) | [Snap How We Interview](https://careers.snap.com/how-we-interview?lang=en-US) |

## All Verified Companies

| Company | Stance | Policy & Exceptions | Source | Verified |
| --- | --- | --- | --- | --- |
| **Adobe** | Restricted | No AI recording, live scribing, or conversation-prompting tools during hiring conversations unless invited. | [Adobe Careers AI Policy](https://careers.adobe.com/us/en/ai-and-your-hiring-experience) | 2026-12-09 |
| **Amazon** | Varies | Coding assessment provides an interactive built-in AI assistant on Amazon's platform; other interview rounds are not covered. | [About Amazon Hiring Update](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon) | 2026-12-09 |
| **Anthropic** | Varies | No AI in live interviews or standard take-homes; exception only when explicitly stated (e.g., performance-engineering take-home). | [Anthropic Candidate AI Guidance](https://www.anthropic.com/candidate-ai-guidance) | 2026-11-26 |
| **Block (incl. Square)** | Varies | No live copy-pasting of AI responses unless permitted; authorized take-homes and some role-specific assessments include AI tools. | [Block AI Hiring Principles](https://block.xyz/careers/our-ai-hiring-principles) | 2026-12-06 |
| **Canva** | Allowed | Candidates are expected to use AI tools such as Cursor, Copilot, and Claude in AI-assisted coding interviews for backend, frontend, and ML roles. | [Canva Engineering Blog](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) | 2026-12-13 |
| **Capital One** | Restricted | No AI tools, external assistance, third-party programs, or transcription services in screens, interviews, or assessments unless authorized. | [Candidate Terms & Conditions (PDF)](https://tbcdn.talentbrew.com/company/234/cms/candidate_terms_and_conditions_2025_1.pdf) | 2026-12-06 |
| **Chime** | Restricted | No AI code generators, research assistants, answer helpers, or recording/transcription tools during interviews without written approval. | [Chime Remote Interviewing Guide](https://careers.chime.com/life-at-chime/the-chime-guide-to-remote-interviewing/) | 2026-12-09 |
| **Cisco** | Restricted | No AI-generated assessments, scripted answers, or real-time coding and design solutions; AI allowed for interview prep. | [Cisco Global Hiring GenAI Guidelines](https://careers.cisco.com/global/en/how-we-hire) | 2026-12-06 |
| **ClickHouse** *(FDE/TAM SQL only)* | Restricted | Live SQL working session is conducted without AI tools (stated on Consulting, FDE, and TAM Ashby postings). | [ClickHouse Ashby Role Posting](https://jobs.ashbyhq.com/clickhouse/c3a55a5b-479c-409c-b5c5-8e0eec6b25f2) | 2026-12-09 |
| **Coinbase** | Allowed | AI tools allowed in live frontend and repository-based backend coding rounds; AI fluency evaluated across junior and senior loops. | [Coinbase Engineering Blog](https://www.coinbase.com/en-gb/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding) | 2026-11-24 |
| **Databricks** | Varies | Core SWE and DE loops require unassisted CodeSignal/CoderPad coding; select AI/GenAI tracks include AI-assisted coding exercises. | [Databricks Interview Prep](https://www.databricks.com/company/careers/interview-prep) | 2026-11-25 |
| **Datadog** | Varies | No AI in standard live coding or assessments (undisclosed use risks disqualification); designated eng rounds allow AI such as Claude. | [Datadog Candidate AI Guidelines](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/) | 2026-12-06 |
| **DoorDash** | Varies | 60-min SWE working session allows BYO IDE with Cursor, Claude Code, or Codex; other live rounds prohibit AI and transcription. | [DoorDash Careers Blog](https://careersatdoordash.com/blog/doordash-is-rebuilding-its-engineering-interviews-around-ai/) | 2026-12-06 |
| **Elastic** | Restricted | No AI in live interviews; Elastic runs AI deception monitoring throughout hiring (misrepresentation risks disqualification/termination). | [Elastic Interview AI Guidelines](https://www.elastic.co/blog/ai-guidelines-interview-process) | 2026-12-06 |
| **Goldman Sachs** | Varies | No external AI in coding screens; 45-min HackerRank Software Diagnostics includes a limited built-in assistant (syntax/UI/clarity). | [Goldman Sachs HackerRank Guide](https://www.goldmansachs.com/careers/blog/guide-to-hackerrank) | 2026-12-06 |
| **Google** | Restricted | No AI tools to answer interview questions or submit AI-generated code; violations result in disqualification. | [Google Virtual Interviews PDF](https://services.google.com/fh/files/misc/general_virtual_interviews_candidate_resource.pdf) | 2026-11-26 |
| **Hudson River Trading** | Restricted | No unauthorized AI tools or LLMs in coding assessments or live interviews; violations risk disqualification, rescinded offers, or ban. | [HRT Engineering Interview Guide](https://www.hudsonrivertrading.com/hrtbeat/engineering-and-interviewing-at-hrt/) | 2026-11-25 |
| **IBM (incl. Confluent)** | Restricted | No AI in coding challenges, assessments, or live interviews unless permitted (covers Confluent post-acquisition); prep allowed. | [IBM Careers Hiring Process Blog](https://www.ibm.com/careers/blog/ibm-hiring-process-details) | 2026-12-09 |
| **Instacart** | Varies | No AI in live interviews or code generation; exception for Senior SWE Karat Next Gen round (candidates must explain validation). | [Instacart AI Usage Guide](https://www.instacart.careers/ai-usage-guide) | 2026-12-06 |
| **Intuit** | Varies | Assess for Awesome engineering loops include dedicated AI proficiency rounds evaluating practical AI and ML integration. | [Intuit Careers Hiring Process](https://www.intuit.com/careers/hiring-process/) | 2026-11-25 |
| **Jane Street** | Varies | Most SWE coding rounds remain unassisted; some 2026+ campus onsites trial LLM-assisted implementation with advance notice. | [Jane Street Tech Blog](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 2026-11-22 |
| **JPMorgan Chase** | Restricted | No software to generate answers during interviews unless invited; experienced SWE rounds test unaided coding and code reading. | [JPMorganChase Digital Handbook (PDF)](https://www.jpmorganchase.com/content/dam/jpmorganchase/documents/careers/jpmc-digital-handbook.pdf) | 2026-12-06 |
| **Lyft** *(Data Science screen)* | Restricted | No AI tools or search engines (e.g., ChatGPT) during the Data Science technical screen; violations may result in disqualification. | [Lyft DS Prep Guide](https://app.careerpuck.com/page/lyft-dstps) | 2026-12-09 |
| **Mastercard** | Restricted | No AI to source live interview answers or record/transcribe without approval (disqualification risk); prep and mock practice allowed. | [Mastercard Hiring Process FAQ](https://careers.mastercard.com/us/en/mastercards-hiring-process) | 2026-12-06 |
| **Meta** | Varies | Only expressly authorized AI allowed; for selected roles, interviewers provide a built-in assistant inside CoderPad. | [Meta Careers Hiring Process](https://www.metacareers.com/hiring-process/) | 2026-11-16 |
| **Microsoft** | Restricted | No outside AI assistance during assessments or live interviews unless explicitly permitted; AI allowed for interview prep. | [Microsoft Hiring Tips](https://careers.microsoft.com/v2/global/en/hiring-tips) | 2026-12-06 |
| **Notion** *(Fullstack SWE)* | Varies | Standard coding rounds prohibit AI; AI-enabled Fullstack round allows Cursor, VS Code + GitHub Copilot, or Claude Code. | [Notion AI-Enabled Coding Guide](https://notion.notion.site/AI-Enabled-Coding-Interview-Fullstack-2e6efdeead058042a444c8bac3dba130) | 2026-12-09 |
| **NVIDIA** | Restricted | No unapproved outside tools such as ChatGPT during interviews; violation results in disqualification. | [NVIDIA How We Hire](https://www.nvidia.com/en-us/about-nvidia/careers/how-we-hire/) | 2026-12-06 |
| **OpenAI** | Varies | Varies by format and team: prohibited in independent live coding screens, allowed or required in agentic coding pilot rounds. | [OpenAI Interview Guide](https://openai.com/interview-guide/) | 2026-12-06 |
| **Perplexity** | Varies | Agentic Coding requires agents; Spike allows Claude Code, Codex CLI, Cursor, or Perplexity; Hands-on allows library docs only. | [Perplexity Spike Round Instructions](https://interviewresources.perplexity.ai/spike-round/instructions/) | 2026-12-06 |
| **Pinterest** | Varies | AI invited in designated assignments and specific live screen sections; prohibited in all other rounds unless explicitly stated. | [Pinterest AI in Hiring Philosophy](https://www.pinterestcareers.com/candidate-hub/our-philosophy-on-ai-in-hiring/) | 2026-11-26 |
| **Robinhood** | Restricted | No LLMs, chat assistants, overlays, AI notetakers, smart glasses, or earbuds in live rounds unless permitted; interviewers use BrightHire. | [Robinhood Careers Interview Guide](https://robinhood.com/us/en/careers/blog/everything-you-need-to-know-about-interviewing-at-robinhood/) | 2026-12-06 |
| **Roblox** | Restricted | No LLMs (e.g., ChatGPT) in coding, debugging, testing, or design (disqualification); syntax lookups allowed only if announced first. | [Interviewing at Roblox](https://careers.roblox.com/interviewing-at-roblox) | 2026-11-25 |
| **Salesforce** | Restricted | No AI in live interviews (unless prompted or accommodated) or HackerRank assessments (monitored via HackerRank Proctor Mode). | [Salesforce Candidate Interview Tips](https://www.salesforce.com/blog/salesforce-candidate-interview-tips/) | 2026-12-09 |
| **ServiceNow** | Restricted | No AI in interviews, online tests, technical challenges, or skill evaluations unless instructed otherwise; AI allowed for prep. | [ServiceNow AI Hiring Guidelines](https://careers.servicenow.com/using-ai-during-the-hiring-process/) | 2026-12-09 |
| **Snap** | Varies | No AI in standard rounds; SWE tracks (Backend, Mobile, Full Stack, ML Infra) include a dedicated AI Assisted Coding round. | [Snap How We Interview](https://careers.snap.com/how-we-interview?lang=en-US) | 2026-12-06 |
| **Snowflake** | Restricted | No AI in applications, take-homes, or live coding (at least one coding round is in person to enforce unassisted work); prep allowed. | [Snowflake AI Cheat Sheet](https://careers.snowflake.com/us/en/blogarticle/ai-cheat-sheet-how-and-when-to-use-ai-in-your-snowflake-interview) | 2026-12-06 |
| **Toast** | Restricted | No real-time AI tools, recording, or transcription bots during interviews or assessments unless told otherwise in advance. | [Toast AI in Hiring](https://careers.toasttab.com/ai-in-hiring) | 2026-12-09 |
| **Two Sigma** | Restricted | No ChatGPT or other AI tools during exams or interviews; any perceived usage may result in disqualification. | [Two Sigma SWE Interview Guide](https://www.twosigma.com/careers/interviewing-for-software-engineering/) | 2026-12-06 |
| **Uber** *(Internship guide)* | Restricted | No ChatGPT, response generators, or code auto-completion in live internship interviews; AI allowed for interview prep. | [Uber Internship Interview Guide](https://jobs.uber.com/en/uber-interview-guide/internship-interview-guide/) | 2026-12-06 |
| **Vercel** *(Fullstack SWE)* | Allowed | BYO machine and preferred AI tools allowed in the Fullstack Coding Challenge; candidates share screen so interviewers observe AI use. | [Vercel Engineering Prep Guide](https://v0-eng-prep-guide.vercel.app/) | 2026-12-06 |
| **Waymo** | Restricted | No AI or LLMs in coding assessments (unless noted) or any live technical, behavioral, or design interview; resume grammar polish only. | [Waymo How We Hire](https://careers.withwaymo.com/how-we-hire) | 2026-12-06 |

## Before Your Loop: Questions to Ask Your Recruiter

- **Which rounds permit AI?** Ask explicitly which stages (online assessment, live coding, debugging, take-home, system design) allow or prohibit AI tools, since rules often vary by level or team.
- **BYO IDE or built-in assistant?** Confirm whether you will work in your own editor with coding agents (Cursor, Claude Code, Copilot) or inside a restricted assistant built into CoderPad or HackerRank.
- **Disable inline autocomplete before screen-sharing.** If a live coding round prohibits AI, turn off Cursor Tab, GitHub Copilot, and IDE inline completions before the call so stray suggestions do not trigger a policy flag.
- **Syntax and documentation lookups.** Clarify whether official language documentation or search engines are allowed during unassisted rounds, and whether you should announce lookups first.
- **Proctoring, monitoring, and recording opt-out.** Ask whether the assessment uses browser proctoring (such as HackerRank Proctor Mode) or AI call recording/note-taking (such as BrightHire), and whether opt-out is available.

## Methodology and Primary-Source Policy

- **Primary sources only.** Every entry cites an official employer careers page, engineering blog, ATS job posting, or recruiting-hosted candidate guide over `https://`. Third-party forums, social threads, prep sites, and aggregators (`teamblind.com`, `glassdoor.com`, `levels.fyi`, `reddit.com`, `leetcode.com`, `1point3acres.com`, `quora.com`, `medium.com`, `x.com`, `twitter.com`, `news.ycombinator.com`, `youtube.com`, `substack.com`, `interviewquery.com`, `tryexponent.com`, `prepfully.com`, `igotanoffer.com`, `interviewing.io`) fail CI validation.
- **Stance definitions.** `Allowed` means official guidance permits AI tools during live coding rounds. `Varies` (`varies_by_round`) means AI tools are permitted in designated rounds, assessments, or tracks and restricted elsewhere. `Restricted` means live interviews and assessments prohibit AI tools unless explicitly authorized.
- **Scope tags.** Entries without a parenthetical scope tag reflect company-wide or general engineering hiring guidance. Entries sourced from a role-specific posting or track-specific guide carry an inline tag (such as `FDE/TAM SQL only` or `Data Science screen`).
- **Single source of truth.** The structured dataset lives in [`data/policies.json`](data/policies.json), including full policy `details`, `prep_allowed`, and `enforcement` metadata. Both `README.md` and [`data/policies.csv`](data/policies.csv) are generated deterministically by [`scripts/validate_and_render.py`](scripts/validate_and_render.py).
- **Verification dates.** `Verified` shows the `observed_on` date (`YYYY-MM-DD`) when the linked source was last checked, backed by a weekly automated link-rot check ([`scripts/check_links.py`](scripts/check_links.py)). Interview formats vary by role, level, and location, so confirm current rules with your recruiter before interviewing.

## How to Submit an Update or Correction

1. **Pull request:** Edit [`data/policies.json`](data/policies.json), keep `companies` sorted alphabetically, and run `python3 scripts/validate_and_render.py` to regenerate `README.md` and `data/policies.csv`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for field rules.
2. **Issue form:** Go to **Issues -> New Issue** (or open [the issue chooser](https://github.com/normalformhq/tech-interview-ai-policies/issues/new/choose)) to submit a policy update or report a broken link or factual correction.

## License

Dataset and documentation (`data/policies.json`, `data/policies.csv`, `README.md`, `CONTRIBUTING.md`) are dedicated to the public domain under CC0 1.0 Universal. Scripts, tests, and automation (`scripts/`, `tests/`, `.github/`) are licensed under the MIT License. See [`LICENSE`](LICENSE).
