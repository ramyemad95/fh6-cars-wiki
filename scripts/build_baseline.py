"""Merge roster.json + wiki_pages.json into baseline.json: decoded in-game spec data and the wiki's cited source URLs per car."""
import json, re, sys
roster = json.load(open('data/roster.json')); pages = json.load(open('data/wiki_pages.json'))
TYPE = {'p':'production','production':'production','l':'production','limited':'production','road':'production','c':'concept','concept':'concept',
        'f':'fictional','fictional':'fictional','t':'pre-tuned','tuned':'pre-tuned','custom':'pre-tuned','a':'aftermarket','after':'aftermarket',
        'aftermarket':'aftermarket','r':'race','race':'race','racing':'race'}
ASP = {'na':'Naturally aspirated','naturally':'Naturally aspirated','st':'Turbocharged','t':'Turbocharged','turbo':'Turbocharged','single':'Turbocharged',
       'tt':'Twin-turbocharged','t2':'Twin-turbocharged','twin':'Twin-turbocharged','qt':'Quad-turbocharged','t4':'Quad-turbocharged','quad':'Quad-turbocharged',
       'tw':'Twin-screw supercharged','ts':'Twin-screw supercharged','screw':'Twin-screw supercharged','rs':'Supercharged','roots':'Supercharged',
       'pd':'Supercharged','pds':'Supercharged','pos':'Supercharged','positive':'Supercharged','s':'Supercharged','sc':'Supercharged','super':'Supercharged',
       '2sc':'Twin-supercharged','tsc':'Twin-supercharged','tc':'Twin-charged','charge':'Twin-charged','charged':'Twin-charged',
       'tch':'Twin-charged hybrid','nah':'Naturally aspirated hybrid','th':'Turbocharged hybrid','tth':'Twin-turbocharged hybrid','t2h':'Twin-turbocharged hybrid',
       'h':'Hybrid','hybrid':'Hybrid','hy':'Hydrogen injected','e':'Electric','elec':'Electric','electric':'Electric','eh':'Electric hybrid','a':'Atomic'}
POS = {'f':'Front','m':'Mid','r':'Rear'}; DRV = {'f':'FWD','r':'RWD','4':'AWD','a':'AWD'}
def template(wt, name):
    i = wt.find('{{' + name)
    if i < 0: return None
    depth, j = 0, i
    while j < len(wt):
        if wt.startswith('{{', j): depth += 1; j += 2; continue
        if wt.startswith('}}', j):
            depth -= 1; j += 2
            if depth == 0: return wt[i:j]
            continue
        j += 1
def fields(tpl):
    out = {}
    for m in re.finditer(r'\|\s*([a-z0-9]+)\s*=\s*([^|\n]*(?:<!--[^>]*-->)?)', tpl or ''): out.setdefault(m.group(1), re.sub(r'<!--.*?-->', '', m.group(2)).strip())
    return out
out = []
for r in roster:
    pg = pages[r['page']]; wt = pg['wikitext'] or ''
    ib = fields(template(wt, 'CarInfobox'))
    fh6 = None
    for m in re.finditer(r'\{\{CarStats\|fh6', wt):
        fh6 = fields(template(wt[m.start():], 'CarStats')); break
    lay = ib.get('layout', '')
    refs = sorted(set(re.findall(r'\{\{ref\|(https?://[^|}]+)', wt) + re.findall(r'<ref>\s*\[?(https?://[^\s\]<]+)', wt)))
    rec = dict(r)
    rec['wiki_url'] = 'https://forza.fandom.com/wiki/' + pg['resolved_title'].replace(' ', '_')
    rec['ingame'] = dict(
        type=TYPE.get(ib.get('type', '').lower(), ib.get('type') or None),
        engine_layout=ib.get('engine') or None, displacement_l=ib.get('disp') or None,
        aspiration=ASP.get(ib.get('aspiration', 'na').lower(), ib.get('aspiration')) if ib.get('aspiration') or ib.get('engine') else None,
        electric=re.sub(r'<[^>]+>', '', ib.get('elec', '')) or None,
        power_hp=ib.get('power') or None, torque_lbft=ib.get('torque') or None, weight_lb=ib.get('weight') or None,
        front_weight_pct=ib.get('front') or None, gears=ib.get('gears') or None,
        engine_position=POS.get(lay[:1]), drivetrain=DRV.get(lay[1:2]) if len(lay) > 1 else None,
        zero_60_s=(fh6 or {}).get('a60'), zero_100_s=(fh6 or {}).get('a100'), top_speed_mph=(fh6 or {}).get('ts'))
    rec['wiki_source_refs'] = refs
    out.append(rec)
json.dump(out, open('data/baseline.json', 'w'), indent=1, ensure_ascii=False)
import collections
print(collections.Counter(x['ingame']['type'] for x in out))
print('no power:', sum(1 for x in out if not x['ingame']['power_hp']), ' no engine:', sum(1 for x in out if not x['ingame']['engine_layout']))
print('cars with wiki refs:', sum(1 for x in out if x['wiki_source_refs']))
print(json.dumps(out[5]['ingame']))
