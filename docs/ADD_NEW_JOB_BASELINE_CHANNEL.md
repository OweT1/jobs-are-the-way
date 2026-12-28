# Adding a New Baseline Job Category Channel

Use this guide when adding a **new baseline job category** (a primary routing category like `INFRA_ENGINEER` / `CYBERSECURITY`). Baseline categories usually come in FT + Intern pairs (2 channels, 4 env vars total if you count both).

For **company-based overlay topics** (Notable/Government/Chinese-style cross-posting that builds on existing baseline categories), see [ADD_NEW_COMPANY_TOPIC.md](./ADD_NEW_COMPANY_TOPIC.md).

## Prerequisites

- Create the FT and Intern Telegram topics and grab their `message_thread_id`s.
- Add IDs to local `.env` and GitHub Actions **variables** for every environment (`develop`, `production`).

## Steps

### 1. Add thread IDs to `.env.example` (and local `.env`)

```env
INFRA_ENGINEER_THREAD_ID=
INFRA_ENGINEER_INTERN_THREAD_ID=
```

### 2. Register settings in `src/core/config.py`

Add required fields (Pydantic maps `UPPER_SNAKE_CASE` env vars automatically):

```python
infra_engineer_thread_id: str
infra_engineer_intern_thread_id: str
```

Missing required fields fail fast at startup (`ValidationError`).

### 3. Wire env vars into GitHub Actions workflows

Export the new vars in all workflows that load `Settings()`:

- `.github/workflows/hourly-message-dev.yml`
- `.github/workflows/hourly-message-prod.yml`
- `.github/workflows/daily-db-cleanup-prod.yml`

```yaml
INFRA_ENGINEER_THREAD_ID: ${{ vars.INFRA_ENGINEER_THREAD_ID }}
INFRA_ENGINEER_INTERN_THREAD_ID: ${{ vars.INFRA_ENGINEER_INTERN_THREAD_ID }}
```

### 4. Define the category in `src/constants.py`

1. Add the base category to `JOB_CATEGORIES`:
   ```python
   JOB_CATEGORIES = [..., "INFRA_ENGINEER", ...]
   ```
2. Add a rich description to `JOB_CATEGORIES_DESCRIPTIONS["INFRA_ENGINEER"]` including:
   - what the role does
   - boundary cases (what maps here vs neighboring categories)
   - common job titles/synonyms
   - common technologies/signals
3. Update neighboring categories' boundary cases so the LLM can disambiguate (important when moving roles out of `OTHERS`/`SOFTWARE_ENGINEER`).
4. If this category should appear in company-based overlay topics (Big Tech/Gov/China), add it to `TECH_JOB_CATEGORIES`.

> Intern categories are not listed separately in `JOB_CATEGORIES`; `_INTERN` is appended by post-processing in `src/utils.py`.

### 5. Map the thread IDs in `src/utils.py`

Add both base and intern mappings in `get_job_thread_id()`:

```python
"INFRA_ENGINEER": settings.infra_engineer_thread_id,
"INFRA_ENGINEER_INTERN": settings.infra_engineer_intern_thread_id,
```

### 6. Validate

```bash
uv run ruff format src/
uv run ruff check src/
```

## Checklist

- [ ] FT + Intern thread IDs added to `.env.example` and local `.env`
- [ ] FT + Intern fields added to `Settings`
- [ ] All 3 workflows export the new vars
- [ ] GitHub Actions variables set for all environments
- [ ] `JOB_CATEGORIES` + `JOB_CATEGORIES_DESCRIPTIONS` updated
- [ ] Neighboring category boundaries updated
- [ ] `TECH_JOB_CATEGORIES` updated (if applicable)
- [ ] `get_job_thread_id()` mappings added (base + intern)
- [ ] `ruff format` / `ruff check` pass
