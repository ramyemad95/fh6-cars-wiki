"""Progress of the designer/price/maker research per batch (data/design_batches.json)."""
import json, os
ROOT = os.path.join(os.path.dirname(__file__), '..')
B = json.load(open(os.path.join(ROOT, 'data', 'design_batches.json')))
def done(t, x):
    if t == 'makers': return os.path.exists(os.path.join(ROOT, 'data', 'makers', x + '.json'))
    p = os.path.join(ROOT, 'data', 'design', f'{x:03d}.json')
    return os.path.exists(p) and 'price' in json.load(open(p))
tot = [0, 0]
for b in B:
    d = sum(done(b['type'], x) for x in b['items']); tot[0] += d; tot[1] += len(b['items'])
    if d < len(b['items']): print(f"batch {b['batch']:2d} {b['type']:6s} {d}/{len(b['items'])}")
print(f'total {tot[0]}/{tot[1]}')
