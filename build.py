#!/usr/bin/env python3
"""Builds the Rosehaven short-link site (GitHub Pages).
The portal address lives in ONE place: PORTAL below. Change it, re-run, push."""
import html, pathlib
PORTAL = 'https://script.google.com/a/~/macros/s/AKfycbwom4tORItE4XPNBTGhbTHgRVzv4fdeHzRGKvLNA-tOBCa45-CszA6ox7dUaTuzfef2/exec'
ROUTES = {  # path -> (resource, link-preview title, description)
    '':            ('brochure',    'Rosehaven',                    'About Rosehaven.'),
    'appeal':      ('appeal',      'Rosehaven · Ban Appeal',       'Sign in with Discord to appeal a Rosehaven ban.'),
    'staff':       ('staff',       'Rosehaven · Staff Application','Sign in with Discord to apply for Rosehaven staff.'),
    'policy':      ('policy',      'Rosehaven · Member Policies',  'Rosehaven member policies (members only).'),
    'handbook':    ('handbook',    'Rosehaven · Policy Handbook',  'The Rosehaven policy handbook.'),
    'privacy':     ('privacy',     'Rosehaven · Terms & Privacy',  'Rosehaven terms and privacy policy.'),
    'aevernaught': ('aevernaught', 'Rosehaven · ÆVERNAUGHT Access','Request ÆVERNAUGHT access (members only).'),
}
PAGE = '''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="robots" content="noindex">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta name="theme-color" content="#8b1e2d">
<meta http-equiv="refresh" content="0;url={url}">
<script>location.replace({url_js});</script>
<style>body{{background:#141012;color:#e8dccb;font:16px/1.5 Georgia,serif;display:grid;place-items:center;min-height:90vh;margin:0}}a{{color:#d9b56a}}</style>
</head><body><p>Opening Rosehaven… <a href="{url}">Continue</a></p></body></html>
'''
out = pathlib.Path(__file__).parent
for path, (res, title, desc) in ROUTES.items():
    url = PORTAL + '?resource=' + res
    d = out / path if path else out
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(PAGE.format(title=html.escape(title), desc=html.escape(desc),
        url=html.escape(url, quote=True), url_js='"' + url.replace('\\', '\\\\').replace('"', '\\"') + '"'), encoding='utf-8')
# Unknown paths go to the About page.
(out / '404.html').write_text((out / 'index.html').read_text(encoding='utf-8'), encoding='utf-8')
(out / '.nojekyll').write_text('')
print('built', len(ROUTES), 'routes into', out)
