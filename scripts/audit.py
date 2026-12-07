"""Cross-record audit for systematic errors the validator can't catch. Prints suspects; changes nothing."""
import glob, json, os, re
ROOT = os.path.join(os.path.dirname(__file__), '..')
base = {b['id']: b for b in json.load(open(os.path.join(ROOT, 'data', 'baseline.json')))}
recs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(ROOT, 'data', 'cars', '*.json')))]
def num(v):
    try: return float(v)
    except (TypeError, ValueError):
        m = re.search(r'\d[\d,]*\.?\d*', str(v or '')); return float(m.group(0).replace(',', '')) if m else None
out = {k: [] for k in ['wheel_hp', 'hp_looks_like_ps', 'ai_labelled_source', 'hp_kw_mismatch', 'implausible_real', 'ingame_typo', 'fandom_as_fact']}
for r in recs:
    s = r['real_specs']; name = f"{r['id']:03d} {r['name']}"
    hp, kw = num(s['power_hp']['value']), num(s['power_kw']['value'])
    t = ' '.join(str(s[k].get(x) or '') for k in ('power_hp', 'power_kw') for x in ('value', 'note')).lower()
    if hp and re.search(r'whp|wheel|rwhp|at the wheels|chassis dyno', t) and not re.search(r'crank|engine dyno|flywheel|not wheel', t):
        out['wheel_hp'].append(f'{name}: {hp} | {s["power_hp"].get("note", "")[:100]}')
    if hp and kw and kw > 20:
        mech, ps = kw * 1.341, kw * 1.3596
        if abs(hp - ps) < 2 and abs(ps - mech) >= 3 and 'ps' not in t and 'cv' not in t:
            out['hp_looks_like_ps'].append(f'{name}: hp {hp} kW {kw} (mech {mech:.0f})')
        if abs(hp - mech) / mech > 0.06 and abs(hp - ps) / ps > 0.06:
            out['hp_kw_mismatch'].append(f'{name}: hp {hp} vs kW {kw} (= {mech:.0f} hp)')
    if hp and (hp > 2100 or hp < 3): out['implausible_real'].append(f'{name}: power_hp {hp}')
    w = num(s['weight_kg']['value'])
    if w and (w < 150 or w > 12000): out['implausible_real'].append(f'{name}: weight_kg {w}')
    for i, src in enumerate(r['sources']):
        u = src.get('url', '')
        if 'bmwgroup-classic' in u or 'created using ai' in json.dumps(src).lower():
            used = [k for k, v in s.items() if i in (v.get('sources') or []) and v.get('confidence') == 'verified' and
                    not any(r['sources'][j].get('type') in ('manufacturer', 'press', 'auction') and j != i for j in v.get('sources', []))]
            out['ai_labelled_source'].append(f'{name}: {u} (verified fields resting on it alone: {used})')
        if 'fandom.com' in u and src.get('type') != 'game': out['fandom_as_fact'].append(f'{name}: {u}')
for b in base.values():
    ig = b['ingame']; p, tq, wt = num(ig['power_hp']), num(ig['torque_lbft']), num(ig['weight_lb'])
    if (tq and p and tq > 4 * p and tq > 600) or (wt and (wt < 300 or wt > 25000)):
        out['ingame_typo'].append(f"{b['id']:03d} {b['name']}: power {p} torque {tq} weight {wt}")
for k, v in out.items():
    print(f'== {k}: {len(v)}'); [print('  ', x) for x in v[:40]]
