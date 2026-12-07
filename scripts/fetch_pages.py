"""Fetch wikitext of every car page in data/roster.json from the Forza Wiki API (50 titles/request, 1.5s apart)."""
import json, sys, time, urllib.parse, urllib.request
roster_path, out_dir = sys.argv[1], sys.argv[2]
roster = json.load(open(roster_path))
titles = sorted({r['page'] for r in roster})
pages = {}
for i in range(0, len(titles), 50):
    chunk = titles[i:i+50]
    q = urllib.parse.urlencode(dict(action='query', prop='revisions', rvprop='content', rvslots='main', redirects=1,
                                    titles='|'.join(chunk), format='json', formatversion=2))
    req = urllib.request.Request('https://forza.fandom.com/api.php?' + q, headers={'User-Agent': 'cars-wiki-research/0.1'})
    d = json.load(urllib.request.urlopen(req, timeout=60))['query']
    norm = {n['from']: n['to'] for n in d.get('normalized', [])}
    redir = {n['from']: n['to'] for n in d.get('redirects', [])}
    got = {p['title']: (p['revisions'][0]['slots']['main']['content'] if 'revisions' in p else None) for p in d['pages']}
    for t in chunk:
        t2 = norm.get(t, t); t3 = redir.get(t2, t2)
        pages[t] = dict(resolved_title=t3, wikitext=got.get(t3))
    print(f'{i+len(chunk)}/{len(titles)}', flush=True)
    time.sleep(1.5)
json.dump(pages, open(f'{out_dir}/wiki_pages.json', 'w'), ensure_ascii=False)
print('missing:', [t for t, v in pages.items() if not v['wikitext']])
