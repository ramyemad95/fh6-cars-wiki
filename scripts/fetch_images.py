"""Resolve each car's FH6 image on the Forza Wiki to a CDN thumbnail URL -> data/images.json.

The image file name comes from the car's wiki page (the 'Horizon' gallery entry). URLs point at the Forza Wiki's
own image CDN (static.wikia.nocookie.net); nothing is downloaded or re-hosted. 50 files per API request, 1.5 s apart.
"""
import json, re, time, urllib.parse, urllib.request
pages = json.load(open('data/wiki_pages.json')); base = json.load(open('data/baseline.json'))
files = {}
for c in base:
    wt = pages[c['page']]['wikitext'] or ''
    m = (re.search(r'(FH6[^|\n\]]*?\.(?:png|jpg|jpeg|webp))\s*\|\s*Horizon', wt, re.I)
         or re.search(r'(FH6[^|\n\]=]*?\.(?:png|jpg|jpeg|webp))', wt, re.I))
    files[c['id']] = 'File:' + m.group(1).strip().replace('_', ' ')
titles = sorted(set(files.values())); info = {}
for i in range(0, len(titles), 50):
    q = urllib.parse.urlencode(dict(action='query', prop='imageinfo', iiprop='url', iiurlwidth=640, redirects=1,
                                    titles='|'.join(titles[i:i+50]), format='json', formatversion=2))
    req = urllib.request.Request('https://forza.fandom.com/api.php?' + q, headers={'User-Agent': 'cars-wiki-research/0.1'})
    d = json.load(urllib.request.urlopen(req, timeout=60))['query']
    norm = {n['from']: n['to'] for n in d.get('normalized', [])}
    got = {p['title']: p.get('imageinfo', [{}])[0] for p in d['pages']}
    for t in titles[i:i+50]:
        ii = got.get(norm.get(t, t)) or {}
        info[t] = dict(thumb=ii.get('thumburl'), full=ii.get('url'), page=ii.get('descriptionurl'))
    print(f'{min(i+50, len(titles))}/{len(titles)}', flush=True); time.sleep(1.5)
out = {str(cid): dict(file=f, **info.get(f, {})) for cid, f in files.items()}
json.dump(out, open('data/images.json', 'w'), indent=1, ensure_ascii=False)
print('with image:', sum(1 for v in out.values() if v.get('thumb')), '/', len(out))
print('missing:', [k for k, v in out.items() if not v.get('thumb')])
