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

Run the isolated Pelican build smoke test with::

    python -m unittest discover -s tests -v

Content
-------

The existing archive is written in reStructuredText and should retain its
current slugs and public URLs. New interconnected notes can be written in
Markdown under ``content/wiki/``. See ``WIKI.md`` for metadata, linking, and
publishing conventions.

Generated files go to ``output/``. Do not edit generated pages directly.
