# Site modernization progress

## Goal and scope

Prepare the Pelican site for Markdown-based, interconnected wiki notes while
keeping the existing reStructuredText archive and published article URLs
intact. The site remains a static Pelican site; Uvicorn is used only for local
serving and integration testing.

## Completed

- Added Pelican and Markdown dependencies in `requirements.txt`.
- Enabled Markdown extras, code highlighting, table-of-contents anchors, and
  `[[slug]]` wiki links in `pelicanconf.py`.
- Documented the new-note metadata and linking conventions in `WIKI.md`.
- Added `content/extra/llms.txt`, published at `/llms.txt`.
- Updated `readme.rst` with build, test, and local-serving instructions.
- Added `requirements-test.txt` for Starlette and Uvicorn.
- Added `site_server.py`, a local static-file ASGI app. It serves `output/` by
  default; `PELICAN_OUTPUT_DIR` can point it at another generated directory.
- Added Makefile targets for running tests and serving the generated site with
  Uvicorn.
- Added an isolated integration test that builds a fixture containing a real
  legacy RST article and a Markdown note, serves the output over Uvicorn, and
  checks the home page, article URL, Markdown link/code rendering, and
  `llms.txt`.

## Validation performed

Run the test suite with:

```powershell
python -m pip install -r requirements-test.txt
python -m unittest discover -s tests -v
```

The test passed: 1 test, OK. A full Pelican build also generated the site.
Uvicorn was started on `127.0.0.1:8000`; the home page, a legacy article, and
`llms.txt` returned HTTP 200.

The Makefile targets were added but could not be run in the validation
environment because GNU Make was not installed. The Python test command and
Uvicorn server were run directly.

## Known issue

Pelican skips the pre-existing `content/py-ML/notes.rst` because its document
title and date metadata are missing. That file was not changed as part of this
work.

## Suggested next steps

1. Add one real Markdown wiki note under `content/wiki/` and validate its
   metadata and links.
2. Add continuous integration so builds and tests run on repository changes.
3. Modernize the visual theme after the content migration workflow is stable.
