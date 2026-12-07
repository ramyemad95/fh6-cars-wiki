"""Parse the Forza Wiki 'Forza Horizon 6/Cars' wikitext into data/roster.json."""
import json, re, sys
src, out = sys.argv[1], sys.argv[2]
text = open(src).read()
RAR = {'c':'Common','r':'Rare','e':'Epic','l':'Legendary','b':'Barn Find','t':'Treasure Car','f':'Forza Edition','fe':'Forza Edition'}
rows, make, unob = [], None, False
for line in text.splitlines():
    if line.startswith('===Unobtainable'): unob = True
    m = re.match(r'<!--\s*(.+?)\s*-->', line)
    if m: make = m.group(1); continue
    if not line.startswith('{{CarListStatsFH6|'): continue
    body = line[len('{{CarListStatsFH6|'):-2]
    parts = [p.strip() for p in body.split('|')]
    named = {}
    pos = []
    for p in parts:
        if re.match(r'^[a-z ]+=', p): k, v = p.split('=', 1); named[k.strip()] = v.strip()
        else: pos.append(p)
    page, disp, year, rar, value, unlock, *stats = pos
    sp, ha, ac, la, br, of, pi, country = (stats + [None]*8)[:8]
    rows.append(dict(
        id=len(rows)+1, make_group=None if unob else make, name=disp or page, page=page, year=int(year) if year.isdigit() else year,
        rarity=RAR.get(rar, rar), value_cr=value, unlock_code=unlock, country=country,
        fh6_stats=dict(speed=sp, handling=ha, acceleration=ac, launch=la, braking=br, offroad=of, pi=pi),
        extra=named, unobtainable=unob))
json.dump(rows, open(out, 'w'), indent=1, ensure_ascii=False)
print(len(rows), 'cars;', len({r['make_group'] for r in rows}), 'makes')
