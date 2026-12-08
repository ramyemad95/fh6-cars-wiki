"""Build site/index.html: the cars wiki, from data/baseline.json + data/cars/*.json.

Every researched car gets normalized category buckets (engine type, aspiration, power band, power-to-weight,
drivetrain, engine position, kind, decade, country, game-vs-real power gap). Where a real value is missing, the
in-game value is used for bucketing and the car is marked so the page can say so. Unresearched cars are listed
with in-game data only, flagged "not researched yet".
"""
import glob, json, os, re

ROOT = os.path.join(os.path.dirname(__file__), '..')
base = json.load(open(os.path.join(ROOT, 'data', 'baseline.json')))
recs = {}
for f in glob.glob(os.path.join(ROOT, 'data', 'cars', '*.json')):
    r = json.load(open(f)); recs[r['id']] = r

COUNTRY = {'usa': 'United States', 'gbr': 'United Kingdom', 'uk': 'United Kingdom', 'jpn': 'Japan', 'ger': 'Germany',
           'ita': 'Italy', 'fra': 'France', 'swe': 'Sweden', 'sw': 'Sweden', 'aus': 'Australia', 'kor': 'South Korea',
           'esp': 'Spain', 'nld': 'Netherlands', 'dnk': 'Denmark', 'cro': 'Croatia', 'aut': 'Austria', 'che': 'Switzerland',
           'chn': 'China', 'can': 'Canada', 'mex': 'Mexico', 'ind': 'India', 'uae': 'UAE', 'rus': 'Russia', 'lbn': 'Lebanon',
           'tur': 'Turkey', 'phl': 'Philippines'}

def num(v):
    if v is None: return None
    if isinstance(v, (int, float)): return float(v)
    m = re.search(r'\d[\d,]*\.?\d*', str(v))
    return float(m.group(0).replace(',', '')) if m else None

def val(r, k):
    return (r['real_specs'].get(k) or {}).get('value') if r else None

def engine_type(layout, fuel, ig):
    s = ' '.join(str(x) for x in (layout, fuel) if x).lower()
    if not s and ig: s = ' '.join(str(x) for x in (ig.get('engine_layout'), ig.get('aspiration')) if x).lower()
    if 'electric' in s and 'hybrid' not in s and not re.search(r'\b(v\d|i\d|flat|w\d|rotary)', s): return 'Electric'
    if 'rotary' in s or 'wankel' in s: return 'Rotary'
    for pat, name in [(r'\bw ?16', 'W16'), (r'\bw ?12', 'W12'), (r'\bv ?16', 'V16'), (r'\bv ?12', 'V12'), (r'\bv ?10', 'V10'),
                      (r'\bv ?8', 'V8'), (r'\bv ?6', 'V6'), (r'\bv ?4', 'V4'), (r'flat[- ]?12|boxer[- ]?12|f12', 'Flat-12'),
                      (r'flat[- ]?6|boxer[- ]?6|\bf6|h6', 'Flat-6'), (r'flat[- ]?4|boxer[- ]?4|\bf4|h4', 'Flat-4'),
                      (r'flat[- ]?(2|twin)|boxer[- ]?(2|twin)|opposed 2|\bf2', 'Flat-2'), (r'\bi ?6|inline[- ]?6|straight[- ]?6', 'Inline-6'),
                      (r'\bi ?5|inline[- ]?5', 'Inline-5'), (r'\bi ?4|inline[- ]?4|straight[- ]?4', 'Inline-4'),
                      (r'\bi ?3|inline[- ]?3', 'Inline-3'),
                      (r'\bi ?2|inline[- ]?(2|twin)|parallel[- ]twin|twin[- ]cylinder|\b2[- ]cylinder', 'Inline-2'),
                      (r'single[- ]cylinder|\bi ?1\b|one[- ]cylinder', 'Single-cylinder'),
                      (r'\bi ?8|inline[- ]?8|straight[- ]?8', 'Inline-8'), (r'turbine', 'Gas turbine')]:
        if re.search(pat, s): return name
    if 'electric' in s: return 'Electric'
    return 'Unknown'

def aspiration(asp, fuel, et):
    s = ' '.join(str(x) for x in (asp, fuel) if x).lower()
    hybrid = 'hybrid' in s
    if et == 'Electric': return 'Electric'
    if 'twin-charg' in s or ('turbo' in s and 'supercharg' in s): b = 'Twin-charged'
    elif re.search(r'quad[- ]?turbo', s): b = 'Quad-turbo'
    elif re.search(r'twin[- ]?turbo|bi[- ]?turbo|tt\b', s): b = 'Twin-turbo'
    elif 'turbo' in s: b = 'Turbocharged'
    elif 'supercharg' in s: b = 'Supercharged'
    elif 'natural' in s or 'n/a' in s: b = 'Naturally aspirated'
    else: return 'Unknown'
    return b + (' hybrid' if hybrid else '')

CYL = {'Single-cylinder': '1', 'Inline-2': '2', 'Flat-2': '2', 'Inline-3': '3', 'Inline-4': '4', 'Flat-4': '4', 'V4': '4',
       'Inline-5': '5', 'V6': '6', 'Inline-6': '6', 'Flat-6': '6', 'V8': '8', 'Inline-8': '8', 'V10': '10',
       'V12': '12', 'W12': '12', 'Flat-12': '12', 'V16': '16', 'W16': '16', 'Rotary': 'Rotary (no cylinders)',
       'Electric': 'Electric (no cylinders)'}

def cylinders(et):
    return CYL.get(et, 'Unknown')

def band(v, steps, last, unit):
    """Bucket v by ascending limits; labels are 'Under X', 'X–Y', 'last+'."""
    if v is None: return 'Unknown'
    lo = None
    for lim in steps:
        if v < lim:
            return f'Under {lim:,} {unit}' if lo is None else f'{lo:,}–{lim - 1:,} {unit}'
        lo = lim
    return f'{last:,}+ {unit}'

def fuel(et, asp, fuel_v, engine_v):
    if et == 'Electric': return 'Electric'
    if asp.endswith('hybrid'): return 'Hybrid'
    s = ' '.join(str(x) for x in (fuel_v, engine_v) if x).lower()
    if re.search(r'diesel|tdi\b|\bcrd', s): return 'Diesel'
    return 'Petrol or other fuel'

def power_band(hp):
    if hp is None: return 'Unknown'
    for lim, name in [(100, 'Under 100 hp'), (200, '100–199 hp'), (300, '200–299 hp'), (400, '300–399 hp'), (500, '400–499 hp'),
                      (600, '500–599 hp'), (800, '600–799 hp'), (1000, '800–999 hp')]:
        if hp < lim: return name
    return '1,000+ hp'

def ptw_band(p):
    if p is None: return 'Unknown'
    for lim, name in [(100, 'Under 100 hp/t'), (150, '100–149 hp/t'), (200, '150–199 hp/t'), (300, '200–299 hp/t'),
                      (400, '300–399 hp/t'), (600, '400–599 hp/t')]:
        if p < lim: return name
    return '600+ hp/t'

def drivetrain(v):
    s = str(v or '').lower()
    if re.search(r'awd|4wd|4x4|all[- ]wheel|four[- ]wheel', s): return 'AWD / 4WD'
    if 'rwd' in s or 'rear' in s: return 'RWD'
    if 'fwd' in s or 'front' in s: return 'FWD'
    return 'Unknown'

def position(v):
    s = str(v or '').lower()
    if s.startswith('mid') or 'rear mid' in s or 'rear-mid' in s: return 'Mid'
    if s.startswith('rear'): return 'Rear'
    if s.startswith('front'): return 'Front'
    return 'Unknown'

IMAGES = json.load(open(os.path.join(ROOT, 'data', 'images.json')))
DESIGN = {}
for f in glob.glob(os.path.join(ROOT, 'data', 'design', '*.json')):
    d = json.load(open(f)); DESIGN[d['id']] = d
MAKER_MAP = json.load(open(os.path.join(ROOT, 'data', 'makers_map.json')))
MAKE_SLUG = {m: e['slug'] for e in MAKER_MAP for m in e['record_makes']}
MAKERS = []
for e in MAKER_MAP:
    f = os.path.join(ROOT, 'data', 'makers', e['slug'] + '.json')
    rec = json.load(open(f)) if os.path.exists(f) else None
    MAKERS.append(dict(slug=e['slug'], name=e['name'], car_ids=e['car_ids'], record=rec))
RARITY = {'barn': 'Barn Find', 'treasure': 'Treasure Car'}
def pi_class(pi):
    pi = num(pi)
    if pi is None: return None
    for lim, c in [(400, 'D'), (500, 'C'), (600, 'B'), (700, 'A'), (800, 'S1'), (900, 'S2')]:
        if pi <= lim: return c
    return 'R'

cars = []
for b in base:
    r = recs.get(b['id']); ig = dict(b['ingame'])
    p_, t_ = num(ig.get('power_hp')), num(ig.get('torque_lbft'))
    if p_ and t_ and t_ > 4 * p_ and t_ > 600:  # e.g. BMW Z4 M Coupe listed at 2262 lb-ft on the Forza Wiki
        ig['torque_lbft'] = f"{ig['torque_lbft']} (Forza Wiki value; looks like a typo)"
    real_hp = num(val(r, 'power_hp')); ig_hp = num(ig.get('power_hp'))
    hp = real_hp if real_hp is not None else (None if r and not r['classification']['is_real'] else ig_hp)
    if r and not r['classification']['is_real']: hp = real_hp if real_hp is not None else ig_hp
    kg = num(val(r, 'weight_kg')); kg_is_real = kg is not None and bool(r and r['classification']['is_real'])
    if kg is None and ig.get('weight_lb'): kg = round(num(ig['weight_lb']) * 0.4536)
    et = engine_type(val(r, 'engine_layout') or val(r, 'engine'), val(r, 'fuel_or_energy'), ig)
    et_from_game = False
    if et == 'Unknown' and r:
        et = engine_type(None, None, ig); et_from_game = et != 'Unknown'
    asp = aspiration(val(r, 'aspiration') if r else ig.get('aspiration'), val(r, 'fuel_or_energy') or ig.get('aspiration'), et)
    if asp == 'Unknown' and ig.get('aspiration'): asp = aspiration(ig['aspiration'], ig['aspiration'], et)
    dt = drivetrain(val(r, 'drivetrain') or ig.get('drivetrain'))
    pos = position(val(r, 'engine_position') or ig.get('engine_position'))
    ptw = round(hp / kg * 1000) if hp and kg else None
    cc = num(val(r, 'displacement_cc')); cc_from_game = False
    if cc is None and num(ig.get('displacement_l')): cc = num(ig['displacement_l']) * 1000; cc_from_game = True
    nm = num(val(r, 'torque_nm'))
    if nm is None and num(val(r, 'torque_lbft')): nm = num(val(r, 'torque_lbft')) * 1.3558
    if nm is None and num(ig.get('torque_lbft')) and 'typo' not in str(ig.get('torque_lbft')): nm = num(ig['torque_lbft']) * 1.3558
    rpm = num(val(r, 'power_rpm')) if r and r['classification']['is_real'] else None
    gap = None
    if r and r['classification']['is_real'] and real_hp and ig_hp:
        gap = round((ig_hp - real_hp) / real_hp * 100)
    cars.append(dict(
        id=b['id'], name=b['name'], year=b['year'], country=COUNTRY.get(b['country'], b['country']),
        rarity=RARITY.get(b['rarity'], b['rarity']), pi=b['fh6_stats']['pi'], cls=pi_class(b['fh6_stats']['pi']),
        value=b['value_cr'], wiki=b['wiki_url'], ingame=ig, unobtainable=b.get('unobtainable', False),
        img=(IMAGES.get(str(b['id'])) or {}).get('thumb'), img_page=(IMAGES.get(str(b['id'])) or {}).get('page'),
        stats={k: num(v) for k, v in b['fh6_stats'].items() if k != 'pi'},
        researched=bool(r), record=r, design=DESIGN.get(b['id']), maker=MAKE_SLUG.get(r['make']) if r else None,
        cats=dict(kind=(r['classification']['kind'].replace('_', ' ') if r else 'not researched yet'),
                  engine=et, cyl=cylinders(et), aspiration=asp,
                  fuel=fuel(et, asp, val(r, 'fuel_or_energy'), val(r, 'engine')),
                  cc='Electric (no engine size)' if et == 'Electric' else band(cc, [1000, 2000, 3000, 4000, 5000, 6000, 7000], 7000, 'cc'),
                  torque=band(round(nm) if nm else None, [200, 400, 600, 800, 1000], 1000, 'N·m'),
                  rpm='Electric (no rev limit to chase)' if et == 'Electric' else band(rpm, [5000, 6000, 7000, 8000, 9000], 9000, 'rpm'), power=power_band(hp), ptw=ptw_band(ptw), drivetrain=dt, position=pos,
                  decade=f"{(b['year'] // 10) * 10}s" if isinstance(b['year'], int) and b['year'] < 2100 else 'Future / fictional',
                  country=COUNTRY.get(b['country'], b['country']), cls=pi_class(b['fh6_stats']['pi']) or 'Unknown',
                  rarity=RARITY.get(b['rarity'], b['rarity']),
                  gap=('n/a' if gap is None else 'Game matches real (±5%)' if abs(gap) <= 5 else
                       'Game stronger than real' if gap > 0 else 'Game weaker than real')),
        hp=hp, hp_is_real=real_hp is not None and bool(r and r['classification']['is_real']), kg_is_real=kg_is_real, engine_from_game=et_from_game, kg=kg, ptw=ptw, gap_pct=gap))

os.makedirs(os.path.join(ROOT, 'site'), exist_ok=True)
tpl = open(os.path.join(ROOT, 'site', 'template.html')).read()
html = tpl.replace('/*__DATA__*/null', json.dumps(cars, ensure_ascii=False).replace('</', '<\\/'))
html = html.replace('/*__MAKERS__*/null', json.dumps(MAKERS, ensure_ascii=False).replace('</', '<\\/'))
open(os.path.join(ROOT, 'site', 'index.html'), 'w').write(html)
print(f'{len(cars)} cars, {sum(c["researched"] for c in cars)} researched, {len(DESIGN)} design records, {sum(1 for m in MAKERS if m["record"])}/{len(MAKERS)} makers -> site/index.html')
