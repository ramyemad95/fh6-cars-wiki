"""Validate design (data/design/NNN.json) and maker (data/makers/<slug>.json) records against DESIGN_RESEARCH.md.
Usage: validate_design.py <file-or-dir> ..."""
import json, os, sys
ROOT = os.path.join(os.path.dirname(__file__), '..')
CONF = {'verified', 'single_source', 'conflicting'}
STYPES = {'manufacturer', 'press', 'wikipedia', 'database', 'auction', 'racing', 'archive', 'game', 'other'}
KINDS = {'manufacturer', 'brand', 'tuner', 'race_builder', 'coachbuilder', 'custom_builder', 'fictional'}
base = {c['id']: c for c in json.load(open(os.path.join(ROOT, 'data', 'baseline.json')))}
makers = {m['slug']: m for m in json.load(open(os.path.join(ROOT, 'data', 'makers_map.json')))}

def check_sources(r, errs):
    n = len(r.get('sources', []))
    for i, s in enumerate(r.get('sources', [])):
        if not str(s.get('url', '')).startswith('http'): errs.append(f'source {i} missing url')
        if s.get('type') not in STYPES: errs.append(f"source {i} bad type {s.get('type')}")
        if 'fandom.com' in str(s.get('url')): errs.append(f'source {i}: Forza Wiki is not a real-world source')
    return n

def check_field(name, f, r, n, errs, allow_empty=True):
    if not isinstance(f, dict): errs.append(f'{name} must be an object'); return
    for k in ('value', 'confidence', 'sources'):
        if k not in f: errs.append(f'{name}: missing {k}')
    v = f.get('value')
    if v in (None, [], ''):
        if f.get('sources') or f.get('confidence'): errs.append(f'{name}: empty value must have no sources/confidence')
        return
    if f.get('confidence') not in CONF: errs.append(f'{name}: bad confidence {f.get("confidence")}')
    if not f.get('sources'): errs.append(f'{name}: value without sources')
    idx(name, f.get('sources', []), n, errs)
    verified(name, f, r, errs)

def idx(name, ids, n, errs):
    for i in ids:
        if not isinstance(i, int) or i < 0 or i >= n: errs.append(f'{name}: source index {i} out of range')

def verified(name, f, r, errs):
    if f.get('confidence') != 'verified': return
    ts = [r['sources'][i].get('type') for i in f.get('sources', []) if isinstance(i, int) and 0 <= i < len(r['sources'])]
    if 'manufacturer' not in ts and not (len(ts) >= 2 and any(t in ('press', 'auction', 'racing', 'archive') for t in ts)):
        errs.append(f'{name}: "verified" needs a manufacturer source, or 2 sources incl. press/auction/racing/archive')

def check_design(path, r):
    errs = []
    for k in ('id', 'name', 'designers', 'design_house', 'design_note', 'sources', 'researched_on'):
        if k not in r: errs.append(f'missing key {k}')
    if errs: return errs
    b = base.get(r['id'])
    if not b: errs.append('unknown id')
    elif b['name'] != r['name']: errs.append(f"name mismatch with baseline: {b['name']!r}")
    if os.path.basename(path) != f"{r['id']:03d}.json": errs.append('file name must be NNN.json matching id')
    n = check_sources(r, errs)
    for j, d in enumerate(r['designers']):
        nm = f'designers[{j}]'
        if not d.get('name') or not d.get('role'): errs.append(f'{nm}: needs name and role')
        if d.get('confidence') not in CONF: errs.append(f'{nm}: bad confidence {d.get("confidence")}')
        if not d.get('sources'): errs.append(f'{nm}: no sources')
        idx(nm, d.get('sources', []), n, errs); verified(nm, d, r, errs)
    check_field('design_house', r['design_house'], r, n, errs)
    if not r['designers'] and not r['design_house'].get('value') and not r['design_note']:
        errs.append('no designer, no design house and no design_note: say what the sources do say')
    if r['design_note'] and not r['sources']: errs.append('design_note without any sources')
    pr = r.get('price')
    if not isinstance(pr, dict): errs.append('missing price (see Part A2)')
    else:
        for k, extra in (('new', ('year', 'market')), ('latest', ('date', 'kind'))):
            f = pr.get(k)
            if not isinstance(f, dict): errs.append(f'price.{k} missing'); continue
            if f.get('value') is None:
                if f.get('sources') or f.get('confidence'): errs.append(f'price.{k}: empty value must have no sources/confidence')
                if not f.get('note'): errs.append(f'price.{k}: null needs a note saying why')
                continue
            if not isinstance(f['value'], (int, float)): errs.append(f'price.{k}: value must be a number')
            if not f.get('currency'): errs.append(f'price.{k}: currency missing')
            elif not (len(f['currency']) == 3 and f['currency'].isupper()): errs.append(f"price.{k}: currency must be an ISO 4217 code (e.g. DEM, not DM)")
            for x in extra:
                if not f.get(x): errs.append(f'price.{k}: {x} missing')
            if k == 'latest' and f.get('kind') not in ('auction sale', 'price guide', 'current list price'):
                errs.append(f"price.latest: bad kind {f.get('kind')}")
            check_field(f'price.{k}', f, r, n, errs)
    return errs

def check_maker(path, r):
    errs = []
    for k in ('slug', 'name', 'kind', 'founded', 'founders', 'origin', 'status', 'parent_now', 'ownership', 'history', 'summary', 'sources', 'researched_on'):
        if k not in r: errs.append(f'missing key {k}')
    if errs: return errs
    if r['slug'] not in makers: errs.append(f"unknown slug {r['slug']} (see data/makers_map.json)")
    if os.path.basename(path) != r['slug'] + '.json': errs.append('file name must be <slug>.json')
    if r['kind'] not in KINDS: errs.append(f"bad kind {r['kind']}")
    n = check_sources(r, errs)
    if not n: errs.append('no sources')
    for k in ('founded', 'founders', 'origin', 'status', 'parent_now'): check_field(k, r[k], r, n, errs)
    for j, o in enumerate(r['ownership']):
        nm = f'ownership[{j}]'
        if not o.get('owner'): errs.append(f'{nm}: no owner')
        for k in ('from', 'to'):
            if o.get(k) is not None and o.get(k) != 'unknown' and not isinstance(o.get(k), int): errs.append(f'{nm}: {k} must be a year (int), "unknown", or null (to: null = still the owner)')
        if o.get('from') is None: errs.append(f'{nm}: from is null; use a year or "unknown"')
        if o.get('confidence') not in CONF: errs.append(f'{nm}: bad confidence')
        if not o.get('sources'): errs.append(f'{nm}: no sources')
        idx(nm, o.get('sources', []), n, errs); verified(nm, o, r, errs)
    if not r['history']: errs.append('history empty')
    for j, h in enumerate(r['history']):
        if not h.get('fact') or not h.get('sources'): errs.append(f'history[{j}]: needs fact and sources')
        idx(f'history[{j}]', h.get('sources', []), n, errs)
    if not r['summary']: errs.append('summary empty')
    return errs

paths = []
for a in sys.argv[1:]:
    paths += sorted(os.path.join(a, f) for f in os.listdir(a) if f.endswith('.json')) if os.path.isdir(a) else [a]
bad = 0
for p in paths:
    try: r = json.load(open(p))
    except Exception as ex: e = [f'bad JSON: {ex}']
    else: e = check_design(p, r) if 'designers' in r or 'id' in r else check_maker(p, r)
    if e: bad += 1; print(p); [print('  -', x) for x in e]
print(f'{len(paths)} checked, {bad} with errors')
sys.exit(1 if bad else 0)
