# Nyble a Day

Source repository for [pseudopoint.net](https://www.pseudopoint.net) — an LLM engineering wiki and archived technical blog built with **MkDocs** (`readthedocs` theme) and optimized to stay under Register4Less's 10 MB hosting limit.

## Setup & Build

Install dependencies and build the static site into `site/`:

```bash
python -m pip install -r requirements.txt
mkdocs build --clean
```

Preview locally with MkDocs live reload:

```bash
mkdocs serve
```

## Local Tests & Uvicorn Preview

Install test dependencies and run the build, size-limit (`< 9.5 MB`), and Uvicorn HTTP verification test:

```bash
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

For interactive local browsing via Uvicorn on port `8000`:

```bash
mkdocs build --clean
uvicorn site_server:app --host 127.0.0.1 --port 8000
```

`site_server.py` serves `site/` by default (override with `MKDOCS_SITE_DIR`).

## Wiki Structure

- `docs/llm/prompts/` — Prompt engineering patterns & system prompts
- `docs/llm/models/` — Local & API model notes and benchmarks
- `docs/workflows/` — RAG, agentic workflows, and IDE integrations
- `docs/archive/` — Historical posts migrated from the original Pelican site
- `theme_overrides/` — ReadTheDocs sidebar customization (including GitHub link)
- `templates/article.md` — Reusable Markdown article template

Generated output goes to `site/` (gitignored). Do not edit generated HTML directly.

## Creating a New Article

Use `new_post.py` to scaffold a dated Markdown article from `templates/article.md` into `docs/<category>/`:

```bash
python new_post.py "Prompt Caching Patterns" --category prompts --tags "llm, caching"
```

Supported `--category` values: `prompts` (default), `models`, `workflows`, `archive`. Run `python new_post.py --help` for all options, or copy `templates/article.md` manually.

## Deployment (Register4Less FTP)

`deploy.py` builds `site/`, verifies the total size is under **9.5 MB**, and uploads via FTPS/FTP using environment variables (`FTP_HOST`, `FTP_USER`, `FTP_PASS`, `FTP_REMOTE_DIR`, optional `FTP_USE_TLS`).

For local deployments, store these in a gitignored `.env` file in `my_blog/` and run:

```bash
python deploy.py
```

To also remove stale remote files/directories not in the current `site/` build (e.g., old Pelican pages):

```bash
python deploy.py --clean-remote
```

A GitHub Actions workflow is also included at `.github/workflows/deploy.yml` for automated builds on push to `master` if repository secrets are configured.
