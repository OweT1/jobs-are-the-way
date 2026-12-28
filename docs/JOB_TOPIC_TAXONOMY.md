# Job Topic Taxonomy

This document defines the Telegram topics used by the bot and how they are classified.

## Topic types

There are 2 topic types:

1. **Baseline topics** (category topics): the primary routing destination for a job based on its classified `job_category`. Every classified job is routed to exactly one baseline topic (FT/intern variant handled by post-processing).
2. **Company-based topics** (overlay topics): extra broadcasts for jobs that already matched a baseline tech category but also belong to a notable company group (e.g. Big Tech / Government / Chinese tech). These build on top of baseline routing and do **not** replace it.

## Main tech roles (baseline)

- Software Engineer
- AI/ML Engineer
- Data Engineer
- Data Scientist
- Data Analyst
- Infra / Cloud / Platform / SRE / DevOps Engineer
- Cybersecurity / Security Engineer / Security Analyst

## Baseline topics

### FT / Intern role topics

- `[FT] Software Engineer` / `[Intern] Software Engineer`
- `[FT] AI/ML Engineer` / `[Intern] AI/ML Engineer`
- `[FT] Data Engineer` / `[Intern] Data Engineer`
- `[FT] Data Scientist` / `[Intern] Data Scientist`
- `[FT] Data Analyst` / `[Intern] Data Analyst`
- `[FT] Infra Engineer` / `[Intern] Infra Engineer`
- `[FT] Cybersecurity` / `[Intern] Cybersecurity`

Intern routing is derived automatically: if the classified category is not `NOT_RELEVANT` and the job title contains `intern` (and category is not already an intern category), `_INTERN` is appended.

### `[FT/Intern - General Tech Programmes]` (`TECH_PROG`)

Summer / graduate technology programmes (FT and intern) where applicants can indicate the tech discipline/stream to apply for. Applies across technical disciplines (including roles that would otherwise be classified as `OTHERS`). Needs further classification improvement.

### `[FT - Others]` / `[Intern - Others]` (`OTHERS`)

Tech-related roles, but not the main tech roles above (e.g. Mobile Development, QA/Test/SDET, IT support/operations). DevOps/SRE/Cloud/Infra and Security now map to their dedicated baseline categories.

### `[FT/Intern - Non-Relevant Roles]` (`NOT_RELEVANT`)

Mostly non-tech roles, or roles outside the target scope. Examples: analyst roles that don't require actual analytics skills (SQL/dashboarding), Product Manager, UI/UX, AI Prompt Engineer roles with no technical aspect, non-technical business functions.

## Company-based topics (overlays)

These receive a copy of a job only when the company matches the configured company set **and** the job's category is in `TECH_JOB_CATEGORIES` (main tech categories). The job is still posted to its baseline topic.

- `[FT - Notable Roles]` (`BIG_TECH_*`): main tech roles from notable/big tech companies.
- `[FT - Government Roles]`: main tech roles from government employers.
- `[FT - Chinese Roles]`: main tech roles from Chinese tech companies.

Company matching is configured via env/GitHub Actions variables (`BIG_TECH_COMPANIES`, `GOVERNMENT_COMPANIES`, `CHINA_TECH_COMPANIES`) with defaults in `src/core/config.py`.

## Retired Topics

- `[Mid/Senior Tech Roles]`: mid/senior tech positions (>= 2 YOE, or minimally a Master's/PhD required). Applies across technical disciplines (including roles that would be classified as `OTHERS`). Retired due to nature of audience, and simplify pipeline.
