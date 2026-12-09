"""Re-add explainer overlays and sfx on the reordered Reel from the source snapshot + cut map, using island files.
usage: python rebuild_ov.py <tag> <files.json>
  <tag>: the tag given to cutreel.py (reads <tag>-snapshot-start.json and <tag>-map.json)
  files.json: {"island_dir": "<folder inside the Edits sandbox>/", "files": {"<first 8 chars of the source aliasId>": "<file name>", ...}}
    maps each explainer overlay in the source project to its 9:16 (top-card) render."""
import json, sys
from ed import call
TAG = sys.argv[1]; F = json.load(open(sys.argv[2]))
snap = json.load(open(f'{TAG}-snapshot-start.json'))['elements']
segs = json.load(open(f'{TAG}-map.json'))['segments']
I = F['island_dir']
FILES = F['files']
rs = call('rippleState'); call('setRippleTiers', {'tier1': False, 'tier2': False})
els = call('elements', {'limit': 1000})['elements']
old = [x for x in els if (x['trackType'] == 'overlay' and x.get('content') == 'video') or x.get('content') == 'localAudio']
for i, x in enumerate(old): call('selectById', {'id': x['id'], 'addToSelection': i > 0})
if old: print('deleted', len(old), call('delete').get('ok'))
alias = {k: call('importToMediaBin', {'path': I + f})['aliasId'] for k, f in FILES.items()}
pieces = []
for o in snap:
    if o['trackType'] == 'video' or o.get('content') not in ('video', 'localAudio'): continue
    k = o['aliasId'][:8]
    if o.get('content') == 'video' and k not in FILES: continue          # chapter card etc.
    if o.get('content') == 'localAudio' and o['endTime'] - o['startTime'] > 5: continue   # music bed: the creator picks music
    for a, b, s in segs:
        st, en = max(a, o['startTime']), min(b, o['endTime'])
        if en - st < 0.25 and o.get('content') == 'video': continue
        if en <= st: continue
        sin = o.get('sourceInPoint', 0) + (st - o['startTime'])
        pieces.append((s + st - a, sin, sin + (en - st), o, k))
pieces.sort(key=lambda p: p[0])
vt = None; at = None; out = []
for t, sin, sout, o, k in pieces:
    vid = o.get('content') == 'video'
    args = {'aliasIds': [alias[k] if vid else o['aliasId']], 'startTime': round(t, 3), 'sourceIn': round(sin, 3), 'sourceOut': round(sout, 3)}
    tr = vt if vid else at
    if tr: args['trackId'] = tr
    try:
        r = call('addMediaPanelItemsToTimeline', args)['added'][0]
    except Exception as e:
        print('FAIL', k, t, str(e)[:200]); continue
    if vid: vt = vt or r['trackId']
    else:
        at = at or r['trackId']; call('setVolume', {'id': r['id'], 'volume': o.get('volume', 0.158)})
    out.append((k, round(r['start'], 2), round(r['end'], 2)))
call('setRippleTiers', {'tier1': rs['tier1RippleEnabled'], 'tier2': rs['tier2RippleEnabled']})
for o in out: print(o)
json.dump(out, open(f'{TAG}-overlays.json', 'w'))
