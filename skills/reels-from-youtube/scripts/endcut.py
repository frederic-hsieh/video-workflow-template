"""Keep [0,T] (+ the outro) or [T,end] of the open project. usage: endcut.py head|tail T"""
import sys, json
from ed import call
mode, T = sys.argv[1], float(sys.argv[2])
E = lambda: call('elements', {'limit': 1000})['elements']
rs = call('rippleState'); call('setRippleTiers', {'tier1': True, 'tier2': True})
els = E(); main = sorted([x for x in els if x['trackType'] == 'video'], key=lambda x: x['startTime'])
outro = main[-1]
c = next(x for x in main if x['startTime'] < T < x['endTime'])
q = call('quietPoint', {'id': c['id'], 'seconds': T, 'window': 0.05}); T = q['seconds'] if q.get('ok') else T
call('splitAt', {'id': c['id'], 'times': [T]}); print('cut at', round(T, 3))
els = E(); main = sorted([x for x in els if x['trackType'] == 'video'], key=lambda x: x['startTime'])
if mode == 'head': gone = [x for x in main if x['startTime'] >= T - 0.01 and x['id'] != outro['id']]
else: gone = [x for x in main if x['endTime'] <= T + 0.01]
for i, x in enumerate(gone): call('selectById', {'id': x['id'], 'addToSelection': i > 0})
print('delete main', len(gone), call('delete').get('ok'))
els = E(); main = sorted([x for x in els if x['trackType'] == 'video'], key=lambda x: x['startTime'])
END = main[-2]['endTime'] if mode == 'head' else main[-1]['endTime']
print('main now', round(main[0]['startTime'], 2), round(main[-1]['endTime'], 2), 'content end', round(END, 2))
call('setRippleTiers', {'tier1': rs['tier1RippleEnabled'], 'tier2': rs['tier2RippleEnabled']})
ov = [x for x in els if x['trackType'] != 'video']
print('overlays', len(ov))
for x in sorted(ov, key=lambda x: x['startTime']):
    if mode == 'head' and x['endTime'] > END + 0.02 or mode == 'tail' and x['startTime'] < 0.0 :
        print('  past end', x.get('content'), round(x['startTime'], 2), round(x['endTime'], 2), (x.get('text') or '')[:14])
json.dump({'T': T, 'END': END}, open(f'endcut-{mode}.json', 'w'))
