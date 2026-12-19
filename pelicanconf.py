#!/usr/bin/env python
# -*- coding: utf-8 -*- #
from __future__ import unicode_literals

AUTHOR = 'Ed Rantanen'
SITENAME = 'Nyble a Day'
SITEURL = ''

PATH = 'content'

TIMEZONE = 'Europe/Paris'

DEFAULT_LANG = 'en'



# themes
THEME = './theme/dev-random'

STATIC_PATHS = [
    'images', 
    'extra',
    'code_snips'
]

EXTRA_PATH_METADATA = {
    'extra/robots.txt': {'path': 'robots.txt'},
    'extra/favicon.ico': {'path': 'favicon.ico'},
    'extra/favicon.png': {'path': 'favicon.png'},
    'extra/llms.txt': {'path': 'llms.txt'}
}

# Markdown is the preferred format for new wiki notes. Existing reStructuredText
# articles continue to use their current URLs.
MARKDOWN = {
    'extensions': ['extra', 'codehilite', 'toc', 'wikilinks'],
    'extension_configs': {
        'toc': {'permalink': True},
        'wikilinks': {'base_url': '/', 'end_url': '.html'}
    }
}



# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (('Pelican', 'http://getpelican.com/'),
         ('Python.org', 'http://python.org/'),
         ('Jinja2', 'http://jinja.pocoo.org/'),
         ('My GitHub', 'https://github.com/erantanen'),)

# Social widget
SOCIAL = (('You can add links in your config file', '#'),
          ('Another social link', '#'),)

DEFAULT_PAGINATION = 8

# Uncomment following line if you want document-relative URLs when developing
#RELATIVE_URLS = True
