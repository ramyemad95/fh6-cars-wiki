"""Validate car records against RESEARCH.md. Usage: validate.py <file-or-dir> ..."""
import json, os, sys
SPEC_KEYS = ['engine','engine_layout','cylinders','displacement_cc','aspiration','fuel_or_energy','electric','power_hp','power_kw',
             'power_rpm','torque_nm','torque_lbft','transmission','drivetrain','engine_position','weight_kg','zero_100_kmh_s',
             'zero_60_mph_s','top_speed_kmh','production_years','units_built','body_style']
KINDS = {'production','limited_production','race','concept','prototype','one_off','modified_build','fictional'}
CONF = {'verified','single_source','conflicting','ingame_only','inferred',None}
STYPES = {'manufacturer','press','wikipedia','database','auction','racing','archive','game','other'}
base = {c['id']: c for c in json.load(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'baseline.json')))}
def check(path):
    errs = []
    try: r = json.load(open(path))
    except Exception as e: return [f'bad JSON: {e}']
    for k in ['id','name','year','make','model','classification','real_specs','unique_facts','ingame_vs_real','notes','sources','researched_on']:
        if k not in r: errs.append(f'missing key {k}')
    if errs: return errs
    b = base.get(r['id'])
    if not b: errs.append('unknown id')
    elif b['name'] != r['name']: errs.append(f"name mismatch with baseline: {b['name']!r}")
    if os.path.basename(path) != f"{r['id']:03d}.json": errs.append('file name must be NNN.json matching id')
    c = r['classification']
    if c.get('kind') not in KINDS: errs.append(f"bad classification.kind {c.get('kind')}")
    if not isinstance(c.get('is_real'), bool): errs.append('classification.is_real must be bool')
    if (c.get('kind') == 'fictional') == c.get('is_real'): errs.append('fictional <-> is_real mismatch')
    n = len(r['sources'])
    if n == 0: errs.append('no sources')
    for i, s in enumerate(r['sources']):
        if not str(s.get('url','')).startswith('http'): errs.append(f'source {i} missing url')
        if s.get('type') not in STYPES: errs.append(f"source {i} bad type {s.get('type')}")
        if 'fandom.com' in str(s.get('url')) and s.get('type') != 'game': errs.append(f'source {i}: Forza Wiki may only be type "game"')
    used = set()
    for k in SPEC_KEYS:
        f = r['real_specs'].get(k)
        if f is None: errs.append(f'real_specs.{k} missing'); continue
        if f.get('confidence') not in CONF: errs.append(f'{k}: bad confidence {f.get("confidence")}')
        if f.get('value') is not None:
            if not f.get('sources'): errs.append(f'{k}: value without sources')
            if f.get('confidence') is None: errs.append(f'{k}: value without confidence')
            if c.get('is_real') and f.get('confidence') == 'ingame_only': errs.append(f'{k}: ingame_only on a real car')
            if f.get('confidence') == 'inferred' and isinstance(f.get('value'), (int, float)): errs.append(f'{k}: "inferred" is not allowed for numbers')
            if f.get('confidence') == 'inferred' and not f.get('note'): errs.append(f'{k}: "inferred" needs a note naming the sourced fact')
            if f.get('confidence') == 'verified':
                ts = [r['sources'][i].get('type') for i in f.get('sources', []) if isinstance(i, int) and i < n]
                if 'manufacturer' not in ts and not (len(ts) >= 2 and any(t in ('press', 'auction', 'racing', 'archive') for t in ts)):
                    errs.append(f'{k}: "verified" needs a manufacturer source, or 2 sources incl. press/auction/racing/archive (wikis/databases alone = single_source)')
        for i in f.get('sources', []):
            if not isinstance(i, int) or i >= n: errs.append(f'{k}: source index {i} out of range')
            used.add(i)
    if not r['unique_facts']: errs.append('no unique_facts')
    for j, u in enumerate(r['unique_facts']):
        if not u.get('sources'): errs.append(f'unique_facts[{j}] without sources')
        for i in u.get('sources', []):
            if not isinstance(i, int) or i >= n: errs.append(f'unique_facts[{j}] bad source index'); continue
            if c.get('is_real') and r['sources'][i].get('type') == 'game' and 'fandom.com' in r['sources'][i]['url']:
                errs.append(f'unique_facts[{j}] cites Forza Wiki')
            used.add(i)
    if not r['ingame_vs_real']: errs.append('ingame_vs_real empty')
    return errs
paths = []
for a in sys.argv[1:]:
    paths += sorted(os.path.join(a, f) for f in os.listdir(a) if f.endswith('.json')) if os.path.isdir(a) else [a]
bad = 0
for p in paths:
    e = check(p)
    if e: bad += 1; print(p); [print('  -', x) for x in e]
print(f'{len(paths)} checked, {bad} with errors')
sys.exit(1 if bad else 0)
