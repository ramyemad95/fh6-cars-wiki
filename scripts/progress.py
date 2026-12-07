"""Show research progress per batch: done = data/cars/NNN.json exists and validates."""
import json, os, subprocess, sys
root = os.path.join(os.path.dirname(__file__), '..')
batches = json.load(open(os.path.join(root, 'data', 'batches.json')))
done = {int(f[:3]) for f in os.listdir(os.path.join(root, 'data', 'cars')) if f.endswith('.json')}
for b in batches:
    ids = range(b['first_id'], b['last_id'] + 1)
    n = sum(1 for i in ids if i in done)
    todo = [i for i in ids if i not in done]
    print(f"batch {b['batch']}: ids {b['first_id']}-{b['last_id']}  {n}/{b['count']} done" + (f"  next: {todo[:10]}" if todo else ''))
print(f'total {len(done)}/689')
