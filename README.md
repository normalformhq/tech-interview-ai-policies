# Tech Interview AI Policies

Primary-sourced registry of official company policies on AI tools (Cursor, Claude Code, GitHub Copilot, ChatGPT) in technical interviews, coding assessments, and preparation.

[![Dataset License: CC0-1.0](https://img.shields.io/badge/dataset-CC0--1.0-0f766e.svg?style=flat)](LICENSE) [![Weekly Link Check](https://github.com/normalformhq/tech-interview-ai-policies/actions/workflows/check-links.yml/badge.svg)](https://github.com/normalformhq/tech-interview-ai-policies/actions/workflows/check-links.yml) [![Companies Tracked](https://img.shields.io/badge/companies-79%20verified-334155.svg?style=flat)](#all-verified-companies)

> Maintained by [NormalForm](https://www.normalform.io). Filter by stance, search by tool, and browse full company interview loop breakdowns on the live interactive tracker: **[normalform.io/companies/ai-policies](https://www.normalform.io/companies/ai-policies)**.

[Summary](#summary) · [Where AI Is Permitted](#where-ai-is-permitted) · [All Verified Companies](#all-verified-companies) · [Recruiter Email Template](#ask-your-recruiter-before-the-loop-copy-paste-template) · [Raw Dataset](#use-the-raw-dataset-json--csv) · [Methodology](#methodology-and-primary-source-policy) · [Contribute](#how-to-submit-an-update-or-correction)

## Summary

![Tech interview AI policy stance breakdown across 79 verified companies](.github/assets/stance-breakdown.svg)

| Stance | Companies | Meaning |
| --- | ---: | --- |
| Allowed | 3 | Official policy permits AI tools in live coding rounds |
| Varies by round | 26 | AI tools are permitted in specific rounds, assessments, or tracks and restricted elsewhere |
| Restricted | 50 | Live interviews and assessments prohibit AI tools unless explicitly authorized |
| **Total verified** | **79** | Latest verification date: `2027-01-01` ([JSON](data/policies.json) · [CSV](data/policies.csv)) |

## Where AI Is Permitted

Companies that allow AI in live coding rounds (3) appear first, followed by companies where AI is permitted in designated rounds, assessments, or tracks (26).

| Company | Where AI Is Allowed | Tools / Environment | Source |
| --- | --- | --- | --- |
| **Canva** *(Backend, frontend and ML)* | AI-assisted coding interview | The tools you prefer: Cursor, GitHub Copilot, Claude | [Canva Engineering Blog](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) |
| **GitLab** | Technical interviews | See the handbook guidelines | [GitLab Handbook](https://handbook.gitlab.com/handbook/hiring/interviewing/technical/) |
| **Roku** *(Early career engineering)* | AI fluency assessment and hands-on exercise | Not specified | [Roku Early Careers Posting](https://www.weareroku.com/jobs/software-engineer-early-careers-ai-ui-san-jose-california-united-states) |
| **Airwallex** *(From a software engineering job post)* | Where you are told AI is allowed | Not specified | [Airwallex Job Posting](https://careers.airwallex.com/job/fe00d5d7-9db3-4a12-8ac2-3e5373857782/software-engineer-spend/) |
| **Amazon** | SDE coding assessment | Assistant built into the coding platform | [About Amazon Hiring Update](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon) |
| **Booking.com** | Some technical roles, ask your recruiter | Not specified | [Booking.com Candidate AI Recommendations](https://careers.booking.com/candidate-ai-usage-recommendations/) |
| **Cloudflare** *(From an engineering job application)* | Optional application project | Not specified | [Cloudflare Job Application](https://job-boards.greenhouse.io/cloudflare/jobs/8105716) |
| **Coinbase** | Coding and debugging interview | The tools you would use at work | [Coinbase Blog](https://www.coinbase.com/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding) |
| **Datadog** | AI coding interview, announced in advance | Not specified | [Datadog Candidate AI Guidelines](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/) |
| **DoorDash** | 60-minute AI-assisted working session | Your own machine and editor: Cursor, Claude Code, Codex | [DoorDash Careers Blog](https://careersatdoordash.com/blog/doordash-is-rebuilding-its-engineering-interviews-around-ai/) |
| **Goldman Sachs** | Software diagnostics test | Limited assistant inside HackerRank | [Goldman Sachs HackerRank Guide](https://www.goldmansachs.com/careers/blog/guide-to-hackerrank) |
| **Google** | Trial code comprehension round, some US software engineers | Provided by Google: Gemini | [Google Virtual Interviews (PDF)](https://services.google.com/fh/files/misc/general_virtual_interviews_candidate_resource.pdf) |
| **Instacart** | Some live technical interviews, some CodeSignal tests | Assistant inside CodeSignal | [Instacart AI Usage Guide](https://www.instacart.careers/ai-usage-guide) |
| **Jane Street** | Some newer onsite interviews | Not specified | [Jane Street Tech Blog](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) |
| **LinkedIn** | Only where the recruiting team or test instructions allow it | Not specified | [LinkedIn AI Usage in Hiring](https://careers.linkedin.com/Howwehire/ai-usage) |
| **Meta** | Many interviews, confirm with your recruiter | Assistant inside CoderPad | [Meta Careers Hiring Process](https://www.metacareers.com/hiring-process/) |
| **Notion** *(Full-stack SWE)* | One onsite coding interview | Your own editor: Cursor, GitHub Copilot, Claude Code | [Notion AI-Enabled Coding Guide](https://notion.notion.site/AI-Enabled-Coding-Interview-Fullstack-2e6efdeead058042a444c8bac3dba130) |
| **OpenAI** | Some assessments, named in your prep materials | Not specified | [OpenAI Interview Guide](https://openai.com/interview-guide/) |
| **Oracle** | Where your interviewer tells you to use it | Not specified | [Oracle Careers Blog](https://blogs.oracle.com/jobsatoracle/navigating-your-job-search-ai-bestpractices) |
| **Perplexity** | Agentic coding and spike interviews | AI coding agents | [Perplexity Hands-on Coding Guide](https://interviewresources.perplexity.ai/hands-on-coding/) |
| **Pinterest** | Some take-homes and parts of a live screen | Not specified | [Pinterest AI in Hiring Philosophy](https://www.pinterestcareers.com/candidate-hub/our-philosophy-on-ai-in-hiring/) |
| **PostHog** | Paid work day project, not its debugging session | Not specified | [PostHog Handbook](https://posthog.com/handbook/people/hiring-process/engineering-hiring) |
| **Red Hat** | Technical interviews on some teams, ask first | Not specified | [Red Hat AI Usage Guidelines](https://www.redhat.com/en/jobs/ai-usage-guidelines) |
| **Shopify** *(Engineering manager)* | Pair programming interview | Your own machine and editor | [Shopify Job Posting](https://www.shopify.com/careers/engineering-manager_227e8512-a274-4253-a0a1-825df6bbc0b9) |
| **Snap** | AI-assisted coding interview | Not specified | [Snap How We Interview](https://careers.snap.com/how-we-interview?lang=en-US) |
| **Uber** *(Data engineering guide)* | Some technical interviews, when your recruiter confirms it | AI agent provided by Uber | [Uber Data Engineering Interview Guide](https://jobs.uber.com/en/uber-interview-guide/data-engineering-interview-guide/) |
| **Vercel** *(Full-stack SWE)* | Full-stack coding interview | Any tools you prefer | [Vercel Engineering Prep Guide](https://v0-eng-prep-guide.vercel.app/) |
| **Wayfair** *(Campus and early career)* | HackerRank, when its assistant is turned on | Assistant inside HackerRank | [Wayfair Campus Interview Prep (PDF)](https://cdn.aboutwayfair.com/a8/c1/f1778e6c4ebb92ab2727a8d82d35/campus-ec-interview-prep-2026-2027.pdf) |
| **Wise** | Take-homes, if you say how you used it | Not specified | [Wise AI in Recruitment](https://wise.jobs/using-ai-in-our-wise-recruitment-process) |

## All Verified Companies

| Company | Stance | Policy & Exceptions | Source | Verified |
| --- | --- | --- | --- | --- |
| **Adobe** | Restricted | No AI recording, live note-taking or prompting tools during hiring conversations, unless Adobe invites you to use them. | [Adobe Careers AI Policy](https://careers.adobe.com/us/en/ai-and-your-hiring-experience) | 2026-12-23 |
| **Agoda** | Restricted | No AI in interviews or take-home work unless Agoda says it is allowed. AI is fine for polishing your application and preparing. | [Agoda Interview Guide](https://careersatagoda.com/interview/) | 2026-12-23 |
| **Airbnb** *(From an engineering job application)* | Restricted | No AI tools during the interview process unless Airbnb explicitly permits it. You agree to this when you apply. | [Airbnb Job Application](https://careers.airbnb.com/positions/8438314/) | 2027-01-01 |
| **Airwallex** *(From a software engineering job post)* | Varies | No AI tools in live interviews unless you are told otherwise. Its engineering interviews also test how well you work with AI, so ask which rounds allow it. | [Airwallex Job Posting](https://careers.airwallex.com/job/fe00d5d7-9db3-4a12-8ac2-3e5373857782/software-engineer-spend/) | 2027-01-01 |
| **Amazon** | Varies | The software engineering coding assessment gives you an interactive AI assistant. The page has no rule for live interviews. | [About Amazon Hiring Update](https://www.aboutamazon.com/news/workplace/artificial-intelligence-resume-jobs-hiring-amazon) | 2026-12-23 |
| **AMD** | Restricted | No AI-generated answers in live interviews, and no AI-written code or writing submitted as your own. AI is fine for preparing. | [AMD Careers](https://www.amd.com/en/corporate/careers.html) | 2026-12-23 |
| **Anthropic** | Restricted | No AI in live interviews or take-homes unless Anthropic says otherwise. Claude is fine for preparing and for polishing your own first draft. | [Anthropic Candidate AI Guidance](https://www.anthropic.com/candidate-ai-guidance) | 2026-12-23 |
| **Arm** *(From an engineering job post)* | Restricted | No AI to complete assessment tasks, and interview answers must be your own. AI is fine for preparing. | [Arm Job Posting](https://careers.arm.com/job/austin/staff-design-engineer-power-management-clock-and-reset/33099/103169993808) | 2027-01-01 |
| **Barclays** *(Experienced hires)* | Restricted | No third-party AI tools in interviews, including transcription bots and meeting assistants. | [Barclays Experienced Hire Applications](https://search.jobs.barclays/experienced-hire-applications) | 2026-12-23 |
| **BlackRock** | Restricted | No AI in live interviews, technical assessments or recorded videos. Some technical roles include a set use of AI, and your recruiter tells you in advance. | [BlackRock AI Interview Guidance](https://careers.blackrock.com/en/ai-interview-guidance) | 2027-01-01 |
| **Block (incl. Square)** | Restricted | No AI in live interviews unless the interviewer or recruiter allows it. AI is fine for preparing, and for take-home work if the instructions allow it. | [Block AI Hiring Principles](https://block.xyz/careers/our-ai-hiring-principles) | 2026-12-23 |
| **Booking.com** | Varies | Advises against AI in interviews, coding tasks and online assessments. Some technical roles test how you use AI, so ask your recruiter. | [Booking.com Candidate AI Recommendations](https://careers.booking.com/candidate-ai-usage-recommendations/) | 2027-01-01 |
| **Box** | Restricted | No AI tools unless Box says otherwise for a specific interview or exercise. It tells you ahead of time. | [Box AI in Our Hiring Process](https://careers.box.com/en/how-we-hire/ai-in-our-hiring-process/) | 2027-01-01 |
| **Canva** *(Backend, frontend and ML)* | Allowed | Backend, frontend and machine learning candidates are expected to use AI tools in technical interviews. | [Canva Engineering Blog](https://www.canva.dev/blog/engineering/yes-you-can-use-ai-in-our-interviews/) | 2026-12-23 |
| **Capital One** | Restricted | No AI tools, outside help or transcription services in screenings, interviews or assessments, unless permission is given. | [Capital One Candidate Terms (PDF)](https://tbcdn.talentbrew.com/company/234/cms/candidate_terms_and_conditions_2025_1.pdf) | 2026-12-23 |
| **Chime** | Restricted | No AI tools in interviews unless Chime approves it in writing. Breaking the rule can disqualify you. | [Chime Remote Interviewing Guide](https://careers.chime.com/life-at-chime/the-chime-guide-to-remote-interviewing/) | 2026-12-23 |
| **Cisco (incl. Splunk)** | Restricted | No AI for scripted answers or for real-time solutions to coding or design problems. AI is fine for preparing and practicing. | [Cisco How We Hire](https://careers.cisco.com/global/en/how-we-hire) | 2026-12-23 |
| **ClickHouse** *(Forward deployed engineer, SQL)* | Restricted | No AI tools in the live SQL session. | [ClickHouse Job Posting](https://jobs.ashbyhq.com/clickhouse/c3a55a5b-479c-409c-b5c5-8e0eec6b25f2) | 2026-12-23 |
| **Cloudflare** *(From an engineering job application)* | Varies | AI-assisted coding is encouraged in the optional application project if you submit your prompt history. We found no published rule for live interviews. | [Cloudflare Job Application](https://job-boards.greenhouse.io/cloudflare/jobs/8105716) | 2027-01-01 |
| **Coinbase** | Varies | AI tools are allowed, and scored, in the coding and debugging interview. Come ready to use the tools you'd use at work. | [Coinbase Blog](https://www.coinbase.com/blog/interviewing-engineers-in-the-ai-era-lessons-from-a-year-of-rebuilding) | 2026-12-23 |
| **CrowdStrike** | Restricted | Do interviews and assessments without AI, unless you are explicitly asked to use it. CrowdStrike says so upfront. | [CrowdStrike Interviewing Guide](https://www.crowdstrike.com/en-us/careers/interviewing/) | 2026-12-23 |
| **Datadog** | Varies | No AI in live coding, assessments or other interviews, except AI coding interviews. Datadog tells you in advance if yours is one. | [Datadog Candidate AI Guidelines](https://careers.datadoghq.com/candidate-experience/interviewing-at-datadog-ai-guidelines/) | 2026-12-23 |
| **Deliveroo** *(Backend engineering)* | Restricted | No AI. AI-written submissions are rejected, and ChatGPT and Copilot are not allowed in live coding. | [Deliveroo Backend Interview Guide](https://careers.deliveroo.co.uk/our-interview-guide-backend-engineering/) | 2026-12-23 |
| **DoorDash** | Varies | AI is expected in the 60-minute AI-assisted session, in your own editor. In other live interviews, no AI unless your interviewer invites you to use it. | [DoorDash Careers Blog](https://careersatdoordash.com/blog/doordash-is-rebuilding-its-engineering-interviews-around-ai/) | 2027-01-01 |
| **Dropbox** | Restricted | AI is not allowed in interviews or assessments unless Dropbox says so. It encourages AI for proofreading and preparing. | [Dropbox How We Hire](https://www.dropbox.jobs/en/how-we-hire/) | 2026-12-23 |
| **eBay** | Restricted | No AI-generated answers during interviews. AI is fine for practice and preparing. | [eBay How We Hire](https://careers.ebayinc.com/how-we-hire/) | 2026-12-23 |
| **Elastic** | Restricted | No AI in interviews. You may prepare with it, but be ready to explain your approach. | [Elastic Interview AI Guidelines](https://www.elastic.co/blog/ai-guidelines-interview-process) | 2026-12-23 |
| **ElevenLabs** *(From an engineering job application)* | Restricted | Live coding interviews are done without AI. The application form asks if you are comfortable with that. | [ElevenLabs Job Application](https://jobs.ashbyhq.com/ElevenLabs/1b90a2b2-1352-458d-b2b7-3900f6e02df5/application) | 2027-01-01 |
| **Etsy** | Restricted | No AI in live interviews. For assignments, be ready to explain which tools you used, including AI. | [Etsy AI Guidance](https://careers.etsy.com/ai-guidance) | 2027-01-01 |
| **Expedia Group** *(Early career SDE)* | Restricted | Do not use AI to answer interview questions. | [Expedia Group SDE Prep Hub](https://careers.expediagroup.com/emergingtalent-prephub-sde/) | 2026-12-23 |
| **GitLab** | Allowed | GitLab encourages AI in its interviews and has guidelines for it. | [GitLab Handbook](https://handbook.gitlab.com/handbook/hiring/interviewing/technical/) | 2026-12-23 |
| **Goldman Sachs** | Varies | The software diagnostics test has a limited built-in AI assistant. It helps with syntax and wording but won't solve the task. | [Goldman Sachs HackerRank Guide](https://www.goldmansachs.com/careers/blog/guide-to-hackerrank) | 2026-12-23 |
| **Google** | Varies | Google is trialing a round where some US software engineering candidates use Gemini. In every other interview the rule is no AI, so ask your recruiter. | [Google Virtual Interviews (PDF)](https://services.google.com/fh/files/misc/general_virtual_interviews_candidate_resource.pdf) | 2027-01-01 |
| **Google DeepMind** | Restricted | No AI in live interviews or interview tasks unless you are told otherwise. AI is fine for preparing. | [Interviewing at Google DeepMind (PDF)](https://storage.googleapis.com/deepmind-media/DeepMind.com/Assets/Docs/interviewing-at-google-deepmind.pdf) | 2026-12-23 |
| **Hudson River Trading** | Restricted | HRT calls using LLMs in the earlier stages cheating, and does not interview those candidates again. | [HRT Engineering Interview Q&A](https://www.hudsonrivertrading.com/hrtbeat/engineering-and-interviewing-at-hrt/) | 2026-12-23 |
| **IBM** | Restricted | No AI in assessments, technical tests, coding challenges or live interviews. AI is fine for preparing and for grammar. | [IBM Application Process](https://www.ibm.com/careers/application-process) | 2026-12-23 |
| **IMC** | Restricted | No AI tools or code generators in assessments, technical questions or written exercises unless IMC allows it. | [IMC Candidate Code of Conduct](https://www.imc.com/us/careers/code-of-conduct) | 2026-12-23 |
| **Instacart** | Varies | Some live technical interviews allow AI, and your interviewer tells you. CodeSignal tests say whether you may use it. | [Instacart AI Usage Guide](https://www.instacart.careers/ai-usage-guide) | 2026-12-23 |
| **Jane Street** | Varies | Most coding interviews are done without AI. Some newer onsite interviews cover using AI to write code. | [Jane Street Tech Blog](https://blog.janestreet.com/software-engineering-interviews-are-changing-a-little/) | 2026-12-23 |
| **JPMorgan Chase** *(Early careers)* | Restricted | No software-made answers during an interview unless you are invited to use AI. AI is fine for practice questions. | [JPMorganChase Digital Handbook (PDF)](https://www.jpmorganchase.com/content/dam/jpmorganchase/documents/careers/jpmc-digital-handbook.pdf) | 2026-12-23 |
| **LinkedIn** | Varies | No AI in live interviews unless the recruiting team tells you in advance. In coding assessments, use it only when the instructions allow it. | [LinkedIn AI Usage in Hiring](https://careers.linkedin.com/Howwehire/ai-usage) | 2026-12-23 |
| **Lyft** *(Data science)* | Restricted | No AI tools or search engines during interviews. Using them can disqualify you. | [Lyft Data Science Prep Guide](https://app.careerpuck.com/page/lyft-dstps) | 2026-12-23 |
| **Mastercard** | Restricted | No AI for interview answers, live or prepared, and no recording or transcribing without approval. AI is fine for mock interviews and grammar. | [Mastercard Hiring Process](https://careers.mastercard.com/us/en/mastercards-hiring-process) | 2026-12-23 |
| **Mercury** | Restricted | No AI in live interviews or technical exercises, and none to draft a take-home, unless your recruiter approves it. | [Mercury AI Usage Guidelines](https://mercury.com/jobs/ai-usage-guidelines) | 2026-12-23 |
| **Meta** | Varies | Many interviews include an AI assistant inside CoderPad, and you are expected to use it. Outside AI tools are not allowed. | [Meta Careers Hiring Process](https://www.metacareers.com/hiring-process/) | 2026-12-23 |
| **Microsoft** | Restricted | No outside help in assessments and interviews unless Microsoft allows it. AI is fine for preparing. | [Microsoft Hiring Tips](https://careers.microsoft.com/v2/global/en/hiring-tips) | 2026-12-23 |
| **Monzo** *(Backend engineering)* | Restricted | No AI models during interviews. AI is fine for research and preparing. | [Monzo Backend Interview Guide](https://monzo.com/blog/demystifying-the-backend-engineering-interview-process) | 2026-12-23 |
| **Notion** *(Full-stack SWE)* | Varies | AI is encouraged in one onsite coding interview. In the others, AI that writes code isn't allowed. | [Notion AI-Enabled Coding Guide](https://notion.notion.site/AI-Enabled-Coding-Interview-Fullstack-2e6efdeead058042a444c8bac3dba130) | 2026-12-23 |
| **NVIDIA** | Restricted | Using unapproved tools such as ChatGPT during an interview disqualifies you. | [NVIDIA How We Hire](https://www.nvidia.com/en-us/about-nvidia/careers/how-we-hire/) | 2026-12-23 |
| **OpenAI** | Varies | Some assessments allow AI and others test you without it. Your prep materials say which. | [OpenAI Interview Guide](https://openai.com/interview-guide/) | 2026-12-23 |
| **Oracle** | Varies | Your interviewer may tell you to use AI tools. Ask if and when it is allowed. AI is encouraged for preparing. | [Oracle Careers Blog](https://blogs.oracle.com/jobsatoracle/navigating-your-job-search-ai-bestpractices) | 2027-01-01 |
| **Perplexity** | Varies | AI agents are allowed in the agentic coding and spike interviews. In hands-on coding, AI can only answer questions such as how a library works. | [Perplexity Hands-on Coding Guide](https://interviewresources.perplexity.ai/hands-on-coding/) | 2026-12-23 |
| **Pinterest** | Varies | AI is invited in some take-homes and parts of a live screen. Everywhere else, assume it isn't allowed. | [Pinterest AI in Hiring Philosophy](https://www.pinterestcareers.com/candidate-hub/our-philosophy-on-ai-in-hiring/) | 2026-12-23 |
| **PostHog** | Varies | AI is allowed for the paid work day project, but not in its debugging session. | [PostHog Handbook](https://posthog.com/handbook/people/hiring-process/engineering-hiring) | 2026-12-23 |
| **Qualcomm** | Restricted | No AI tools, bots or automated help in interviews unless Qualcomm asks for it. No recording or transcribing. | [Qualcomm Interview Policy](https://www.qualcomm.com/site/privacy/qualcomm-interview-policy) | 2026-12-23 |
| **Red Hat** | Varies | Some teams allow AI in technical interviews. Ask first and say so if you use it. No AI in business or panel interviews. | [Red Hat AI Usage Guidelines](https://www.redhat.com/en/jobs/ai-usage-guidelines) | 2026-12-23 |
| **Robinhood** | Restricted | No AI tools in live interviews or assessments unless Robinhood says otherwise. That includes smart glasses, earbuds, AI notetakers and chat models. | [Robinhood Interview Guide](https://robinhood.com/us/en/careers/blog/everything-you-need-to-know-about-interviewing-at-robinhood/) | 2026-12-23 |
| **Roblox** *(Engineering)* | Restricted | No LLMs for coding, debugging, tests or system design in technical interviews. Looking up syntax is fine if you tell your interviewer. | [Interviewing at Roblox](https://careers.roblox.com/interviewing-at-roblox) | 2026-12-23 |
| **Roku** *(Early career engineering)* | Allowed | Early-career engineers are expected to use AI tools. An AI fluency assessment or a hands-on exercise tests it directly. | [Roku Early Careers Posting](https://www.weareroku.com/jobs/software-engineer-early-careers-ai-ui-san-jose-california-united-states) | 2026-12-23 |
| **Salesforce** | Restricted | No AI in the interview or the HackerRank test unless your interviewer asks you to use it. AI is fine for preparing. | [Salesforce Candidate Interview Tips](https://www.salesforce.com/blog/salesforce-candidate-interview-tips/) | 2026-12-23 |
| **Samsara** *(From an engineering job application)* | Restricted | No AI tools in any part of the interview process. You agree to this when you apply. | [Samsara Job Application](https://www.samsara.com/company/careers/roles/7858719) | 2027-01-01 |
| **SAP** | Restricted | No AI tools in video, phone or recorded interviews. Any AI help in an online assessment counts as cheating. | [SAP Use of AI in Recruiting](https://jobs.sap.com/en/how-we-hire/use-of-ai-in-the-recruiting-process/) | 2027-01-01 |
| **Sentry** | Restricted | Use AI to prepare, but not during interviews. Searching online, including documentation, is fine in technical interviews. | [Sentry Candidate Guide (PDF)](https://sentry.io/astro-assets/careers/interviewing-at-sentry-candidate-guide.pdf) | 2026-12-25 |
| **ServiceNow** | Restricted | Do interviews, tests and technical challenges without AI unless ServiceNow says otherwise. AI is fine for preparing. | [ServiceNow AI Hiring Guidelines](https://careers.servicenow.com/using-ai-during-the-hiring-process/) | 2026-12-23 |
| **Shopify** *(Engineering manager)* | Varies | Engineering managers do a pair programming interview in their own editor, using AI. We found no published rule for its other interviews. | [Shopify Job Posting](https://www.shopify.com/careers/engineering-manager_227e8512-a274-4253-a0a1-825df6bbc0b9) | 2027-01-01 |
| **Siemens** | Restricted | No AI in live interviews or assessments, unless the test is about AI skills. AI is fine for proofreading, translation and preparing. | [Siemens How to Apply](https://www.siemens.com/en-us/company/jobs/how-to-apply/) | 2026-12-23 |
| **Snap** | Varies | AI is used in the AI-assisted coding interview. In every other interview it isn't allowed unless you are told so. | [Snap How We Interview](https://careers.snap.com/how-we-interview?lang=en-US) | 2026-12-23 |
| **Snowflake** | Restricted | No AI in coding interviews, assessments or take-homes. AI is fine for preparing and polishing your resume. | [Snowflake AI Cheat Sheet](https://careers.snowflake.com/us/en/blogarticle/ai-cheat-sheet-how-and-when-to-use-ai-in-your-snowflake-interview) | 2026-12-23 |
| **Toast** | Restricted | No live AI tools in interviews or assessments unless told otherwise. AI is fine for preparing. | [Toast AI in Hiring](https://careers.toasttab.com/ai-in-hiring) | 2026-12-23 |
| **Twilio** | Restricted | No AI tools to create or feed answers in live interviews. Do assessments on your own. | [Twilio Candidate AI Policy (PDF)](https://www.twilio.com/content/dam/twilio-com/global/en/company/jobs/candidate-assets/candidate-ai-responsible-use-policy.pdf) | 2027-01-01 |
| **Two Sigma** | Restricted | ChatGPT and other AI tools are strictly prohibited. If Two Sigma thinks you used one, it can disqualify you. | [Two Sigma SWE Interview Guide](https://www.twosigma.com/careers/interviewing-for-software-engineering/) | 2026-12-23 |
| **Uber** *(Data engineering guide)* | Varies | No AI unless your recruiter says so. Some technical interviews provide an AI agent, and your recruiter will tell you ahead of time. | [Uber Data Engineering Interview Guide](https://jobs.uber.com/en/uber-interview-guide/data-engineering-interview-guide/) | 2026-12-23 |
| **Vercel** *(Full-stack SWE)* | Varies | You may use AI in the full-stack coding interview. Interviewers watch how and where you use it. | [Vercel Engineering Prep Guide](https://v0-eng-prep-guide.vercel.app/) | 2026-12-23 |
| **Wayfair** *(Campus and early career)* | Varies | Campus and early career: only HackerRank's built-in assistant, and only when it is turned on. ChatGPT, Claude and GitHub Copilot are not allowed. | [Wayfair Campus Interview Prep (PDF)](https://cdn.aboutwayfair.com/a8/c1/f1778e6c4ebb92ab2727a8d82d35/campus-ec-interview-prep-2026-2027.pdf) | 2026-12-23 |
| **Waymo** | Restricted | No AI in live interviews. No AI in coding assessments unless the instructions say so. | [Waymo How We Hire](https://careers.withwaymo.com/how-we-hire) | 2026-12-23 |
| **Wise** | Varies | No AI in live interviews, including pair programming and system design. AI is encouraged in take-homes if you say how you used it. | [Wise AI in Recruitment](https://wise.jobs/using-ai-in-our-wise-recruitment-process) | 2026-12-23 |
| **Yandex** *(Backend coding)* | Restricted | AI assistants such as Copilot, ChatGPT and Cursor are not allowed while you solve coding tasks. Standard autocomplete is fine. | [Yandex Backend Interview Guide](https://yandex.ru/jobs/interview/backend) | 2026-12-23 |
| **Zalando** | Restricted | No AI for coding challenges or case studies unless Zalando says otherwise, and no reading AI-written scripts in interviews. | [Zalando Jobs Blog](https://jobs.zalando.com/en/blog/using-generative-ai-for-your-job-application) | 2027-01-01 |
| **Zscaler** | Restricted | No AI help in live interviews or live coding, unless a challenge is designed to include it. AI is fine for preparing. | [Zscaler Candidate AI Guide](https://www.zscaler.com/aicandidateguide) | 2026-12-23 |

## Ask Your Recruiter Before the Loop (Copy-Paste Template)

Policies vary by team, level, and interview stage. Send this before your loop so you know what to enable or disable before screen-sharing:

```text
Subject: Quick question on IDE and AI tool guidelines before my upcoming loop

Hi [Recruiter Name], before my upcoming technical interviews, could you confirm which rounds permit AI coding tools (such as Cursor, GitHub Copilot, Claude Code, or a built-in assessment assistant) and which rounds should be completed without AI?
For any unassisted rounds, should I disable inline editor autocomplete in advance, and are official language docs allowed during the session?
Finally, will any stage use browser proctoring or AI call recording/note-taking?
```

### Quick Pre-Loop Checklist

- **Confirm round-by-round rules.** Online assessments, live coding, debugging, take-homes, and system design often carry different rules at the same company.
- **Clarify BYO IDE vs. built-in assistant.** Ask whether you will work in your own editor with coding agents or inside a platform-provided assistant (such as CoderPad or HackerRank).
- **Disable inline autocomplete before unassisted rounds.** Turn off Cursor Tab, GitHub Copilot, and IDE inline completions before screen-sharing so stray suggestions do not trigger a policy flag.
- **Verify docs and search rules.** Ask whether official language documentation is permitted during unassisted rounds and whether you should announce lookups first.
- **Check proctoring and recording.** Confirm whether assessments use browser proctoring or AI call notetakers (such as BrightHire) and whether opt-out is available.

## Use the Raw Dataset (`JSON` / `CSV`)

Both machine-readable files are public domain (`CC0-1.0`) and served directly from `main` for researchers, journalists, and job boards.

**Filter AI-enabled companies with `curl` + `jq`:**

```bash
curl -sL https://raw.githubusercontent.com/normalformhq/tech-interview-ai-policies/main/data/policies.json | jq -r '.companies[] | select(.stance != "restricted") | [.company, .stance, .allowed_round] | @tsv'
```

**Load directly into Python with `pandas`:**

```python
import pandas as pd
df = pd.read_csv("https://raw.githubusercontent.com/normalformhq/tech-interview-ai-policies/main/data/policies.csv")
print(df["stance"].value_counts())
```

## Methodology and Primary-Source Policy

- **Primary sources only.** Every entry cites an official employer careers page, engineering blog, ATS job posting, or recruiting-hosted candidate guide over `https://`. Third-party forums, social threads, prep sites, and aggregators (`teamblind.com`, `glassdoor.com`, `levels.fyi`, `reddit.com`, `leetcode.com`, `1point3acres.com`, `quora.com`, `medium.com`, `x.com`, `twitter.com`, `news.ycombinator.com`, `youtube.com`, `substack.com`, `interviewquery.com`, `tryexponent.com`, `prepfully.com`, `igotanoffer.com`, `interviewing.io`) fail CI validation.
- **Stance definitions.** `Allowed` means official guidance permits AI tools during live coding rounds. `Varies` (`varies_by_round`) means AI tools are permitted in designated rounds, assessments, or tracks and restricted elsewhere. `Restricted` means live interviews and assessments prohibit AI tools unless explicitly authorized.
- **Scope tags.** Entries without a parenthetical scope tag reflect company-wide or general engineering hiring guidance. Entries sourced from a role-specific posting or track-specific guide carry an inline tag (such as `Forward deployed engineer, SQL` or `Data science`).
- **Single source of truth.** The structured dataset lives in [`data/policies.json`](data/policies.json), including full policy `details`, `prep_allowed`, and `enforcement` metadata. `README.md`, [`data/policies.csv`](data/policies.csv), and [`.github/assets/stance-breakdown.svg`](.github/assets/stance-breakdown.svg) are generated deterministically by [`scripts/validate_and_render.py`](scripts/validate_and_render.py).
- **Verification dates.** `Verified` shows the `observed_on` date (`YYYY-MM-DD`) when the linked source was last checked, backed by a weekly automated link-rot check ([`scripts/check_links.py`](scripts/check_links.py)). Interview formats vary by role, level, and location, so confirm current rules with your recruiter before interviewing.

## How to Submit an Update or Correction

1. **Pull request:** Edit [`data/policies.json`](data/policies.json), keep `companies` sorted alphabetically, and run `python3 scripts/validate_and_render.py` to regenerate `README.md`, `data/policies.csv`, and `.github/assets/stance-breakdown.svg`. See [`CONTRIBUTING.md`](CONTRIBUTING.md) for field rules.
2. **Issue form:** Go to **Issues -> New Issue** (or open [the issue chooser](https://github.com/normalformhq/tech-interview-ai-policies/issues/new/choose)) to submit a policy update or report a broken link or factual correction.

## License

- **Dataset & documentation** (`data/policies.json`, `data/policies.csv`, `README.md`, `CONTRIBUTING.md`, `.github/assets/stance-breakdown.svg`): Public domain under **CC0 1.0 Universal** — see [`LICENSE`](LICENSE).
- **Scripts, tests, and automation** (`scripts/`, `tests/`, `.github/workflows/`): **MIT License** — see [`scripts/LICENSE`](scripts/LICENSE).
