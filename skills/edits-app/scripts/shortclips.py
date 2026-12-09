"""List (and with --fix delete) stray main-track fragments in the open Edits project.
A stray fragment is shorter than MAX s and its source jumps on both sides (it isn't continuous with either neighbour),
so it shows a few frames from elsewhere in the source. Continuous splits are only listed (invisible when played).
usage: shortclips.py [--fix] [--max 0.2]"""
import sys, json
from edits_mcp import rpc
def call(name, args=None):
    r = rpc("tools/call", {"name": name, "arguments": args or {}})["result"]
    txt = r["content"][0]["text"] if r.get("content") else ""
    if r.get("isError"): raise RuntimeError(f"{name}: {txt[:500]}")
    try: return json.loads(txt)
    except ValueError: return txt
MAX = float(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 0.2
E = lambda: call('elements', {'limit': 1000})['elements']
els = E(); m = sorted([x for x in els if x['trackType'] == 'video'], key=lambda x: x['startTime'])
caps = [x for x in els if x.get('content') == 'text']
cont = lambda a, b: abs(a['sourceOutPoint'] - b['sourceInPoint']) < 0.02 and a.get('aliasId') == b.get('aliasId')
stray = []
for i, x in enumerate(m[:-1]):
    d = x['endTime'] - x['startTime']
    if d >= MAX: continue
    inC = i > 0 and cont(m[i - 1], x); outC = cont(x, m[i + 1])
    kind = 'split' if inC or outC else 'STRAY'
    words = [c['text'][:14] for c in caps if c['startTime'] < x['endTime'] - 0.01 and c['endTime'] > x['startTime'] + 0.01]
    print(f"{kind:5} {x['startTime']:7.2f} {d:.2f}s src {x['sourceInPoint']:.2f}-{x['sourceOutPoint']:.2f} {words}")
    if kind == 'STRAY': stray.append(x)
print(len(stray), 'stray')
if '--fix' in sys.argv and stray:
    json.dump(els, open('shortclips-before-fix.json', 'w'))
    rs = call('rippleState'); call('setRippleTiers', {'tier1': True, 'tier2': True})
    for x in sorted(stray, key=lambda x: -x['startTime']):
        before = {e['id']: e for e in E()}
        tf = {i: call('getTransform', {'id': i}) for i, e in before.items() if e['trackType'] == 'overlay' and e.get('content') == 'video'}
        call('selectById', {'id': x['id']}); print('deleted', round(x['startTime'], 2), call('delete').get('ok'))
        d = x['endTime'] - x['startTime']; now = {e['id'] for e in E()}
        # Ripple also deletes overlays that start inside the fragment (this once lost a card). Re-add media ones in sync.
        for e in before.values():
            if e['id'] in now or e['id'] == x['id']: continue
            if e.get('content') not in ('video', 'localAudio'):
                print('  LOST, re-add by hand:', e.get('content'), round(e['startTime'], 2), (e.get('text') or '')[:14]); continue
            st = max(x['startTime'], e['startTime'] - d)                  # content after the fragment moved left by d
            sin = e.get('sourceInPoint', 0) + (st + d - e['startTime'])
            try:
                r = call('addMediaPanelItemsToTimeline', {'aliasIds': [e['aliasId']], 'startTime': round(st, 4), 'sourceIn': round(sin, 4),
                                                         'sourceOut': round(e['sourceOutPoint'], 4), 'trackId': e['trackId']})['added'][0]
            except RuntimeError:                                          # the previous clip on the track still ends at the old start
                st = e['startTime']; sin = e.get('sourceInPoint', 0) + d
                r = call('addMediaPanelItemsToTimeline', {'aliasIds': [e['aliasId']], 'startTime': round(st, 4), 'sourceIn': round(sin, 4),
                                                         'sourceOut': round(e['sourceOutPoint'], 4), 'trackId': e['trackId']})['added'][0]
            if e['id'] in tf:
                t = tf[e['id']]
                call('setTransforms', {'items': json.dumps([{'id': r['id'], 'x': t['x'], 'y': t['y'], 'scale': t['scale'], 'allowBeyondCanvas': True}])})
            if e.get('content') == 'localAudio': call('setVolume', {'id': r['id'], 'volume': e.get('volume', 1)})
            print('  re-added', e.get('content'), round(r['start'], 2), round(r['end'], 2))
    call('setRippleTiers', {'tier1': rs['tier1RippleEnabled'], 'tier2': rs['tier2RippleEnabled']})
    call('saveProject')
