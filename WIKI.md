# Markdown wiki notes

The existing posts under `content/` remain the published archive. Add new,
connected notes under `content/wiki/` as Markdown files; use subdirectories to
group notes by topic.

## Metadata

Start each note with Pelican's Markdown metadata, followed by a blank line:

```text
Title: A descriptive title
Date: 2026-12-19 12:00
Author: Ed Rantanen
Category: wiki
Slug: a-unique-note-slug
Tags: topic, another-topic
Summary: A one-sentence description for listings and feeds.
Status: draft
```

Change `Status` to `published` when the note is ready to appear on the site.
Keep `Slug` unique across the whole site: existing article URLs are flat
(`/<slug>.html`) and must remain stable.

## Linking notes

Use the Markdown wikilink syntax `[[a-unique-note-slug]]` to link to another
note. The link target is its Pelican `Slug`, not its source filename or title.
Normal Markdown links are also supported.

## Build

Install the dependencies with `python -m pip install -r requirements.txt`, then
build with `pelican content -o output -s pelicanconf.py`. Existing RST posts
and new Markdown notes are processed by the same Pelican build.
