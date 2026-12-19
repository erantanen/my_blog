==========
Nyble a Day
==========

This repository contains the Pelican source for `pseudopoint.net
<https://www.pseudopoint.net>`_.

Build
=====

Install the dependencies and generate the site::

    python -m pip install -r requirements.txt
    pelican content -o output -s pelicanconf.py

Run a local development server with::

    pelican --listen --autoreload content -o output -s pelicanconf.py

Tests
=====

Install test dependencies and run the Pelican build and local Uvicorn HTTP test
with::

    python -m pip install -r requirements-test.txt
    python -m unittest discover -s tests -v

The test builds into a temporary directory, starts Uvicorn on localhost, checks
the generated pages over HTTP, and shuts the server down.

For interactive local browsing, build the site and run::

    python -m pelican content -o output -s pelicanconf.py
    uvicorn site_server:app --host 127.0.0.1 --port 8000

Or use ``make serve-uvicorn`` to build and serve it in one step. The server
serves ``output/`` by default; set ``PELICAN_OUTPUT_DIR`` to serve another
build directory.

Content
-------

The existing archive is written in reStructuredText and should retain its
current slugs and public URLs. New interconnected notes can be written in
Markdown under ``content/wiki/``. See ``WIKI.md`` for metadata, linking, and
publishing conventions.

Generated files go to ``output/``. Do not edit generated pages directly.
