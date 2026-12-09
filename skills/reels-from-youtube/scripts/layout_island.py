"""Island-safe 9:16 layout: explainers (extended files, 1010 px tall) at the top, the speaker below; full frame elsewhere."""
import json
from ed import call
SF, YF = 1550 / 810, (1010 + 775) / 2560      # speaker under a card
E = lambda: call('elements', {'limit': 1000})['elements']
ovs = lambda els: sorted([x for x in els if x['trackType'] == 'overlay' and x.get('content') == 'video'], key=lambda x: x['startTime'])
# 1. close tiny gaps between cards (move the later card back)
o = ovs(E())
for p, q in zip(o, o[1:]):
    g = q['startTime'] - p['endTime']
    if 0.01 < g < 0.35: call('move', {'id': q['id'], 'toSeconds': p['endTime']}); print('closed gap', round(p['endTime'], 2), round(g, 2))
els = E(); o = ovs(els)
top = []
for x in o:
    if top and x['startTime'] - top[-1][1] < 0.05: top[-1][1] = max(top[-1][1], x['endTime'])
    else: top.append([x['startTime'], x['endTime']])
print('top', [[round(a, 2), round(b, 2)] for a, b in top])
# 2. face-centred fill x for every main clip
r = call('autoReframe', {'subject': 'largestFace', 'motion': 'static', 'wideShotPolicy': 'crop'})
while r.get('status') == 'running': r = call('jobStatus', {'id': r['jobId']})
print('autoReframe', r.get('ok'))
# 3. split main clips at card edges
edges = [t for ab in top for t in ab]
for x in [x for x in E() if x['trackType'] == 'video']:
    ts = [t for t in edges if x['startTime'] + 0.05 < t < x['endTime'] - 0.05]
    if ts: call('splitAt', {'id': x['id'], 'times': ts})
# 4. transforms
items = [{'id': x['id'], 'x': 0.5, 'y': 505 / 2560, 'scale': 1} for x in ovs(E())]
for x in [x for x in E() if x['trackType'] == 'video']:
    t = call('getTransform', {'id': x['id']}); s3 = t['scale']
    mid = (x['startTime'] + x['endTime']) / 2
    if any(a <= mid <= b for a, b in top):
        items.append({'id': x['id'], 'x': 0.5 + (t['x'] - 0.5) * SF / s3, 'y': YF, 'scale': SF, 'allowBeyondCanvas': True})
    else:
        items.append({'id': x['id'], 'x': t['x'], 'y': 0.5, 'scale': s3, 'allowBeyondCanvas': True})
print('setTransforms', call('setTransforms', {'items': json.dumps(items)}).get('ok'), len(items))
json.dump(top, open('layout-top.json', 'w'))
