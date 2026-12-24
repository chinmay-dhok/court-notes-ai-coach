#!/usr/bin/env python3
"""Inline every img/*.webp and img/*.gif into the report so it works as one offline HTML file.
usage: 07_standalone_html.py SITE_DIR OUT.html
"""
import base64, re, os, sys, json
d, out = sys.argv[1], sys.argv[2]
s = open(os.path.join(d, 'index.html')).read()
imgs = {}
for n in os.listdir(os.path.join(d, 'img')):
    if n.endswith('.webp'):
        imgs[n[:-5]] = 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(d, 'img', n), 'rb').read()).decode()
    elif n.endswith('.gif'):
        imgs[n[:-4]] = 'data:image/gif;base64,' + base64.b64encode(open(os.path.join(d, 'img', n), 'rb').read()).decode()
# Store every image/GIF once in const IMG and hydrate all <img> tags immediately on script load
s = re.sub(r'src="img/([\w.-]+)\.(?:webp|gif)"',
           r'data-hydrate="\1" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"', s)
hydrate_js = 'document.querySelectorAll("img[data-hydrate]").forEach(el=>{if(IMG[el.dataset.hydrate])el.src=IMG[el.dataset.hydrate]});\n'
k = s.index('<script>\n')
s = s[:k] + '<script>\nconst IMG=' + json.dumps(imgs) + ';\n' + hydrate_js + s[k + len('<script>\n'):]
assert 'src="img/' not in s
head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
        '<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')
i = s.rindex('</style>') + len('</style>')
open(out, 'w').write(head + s[:i] + '\n</head>\n<body>\n' + s[i:] + '\n</body>\n</html>\n')
print(out, os.path.getsize(out) // 1024, 'KB')
