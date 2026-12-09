"""Duplicate a YouTube project and cut it into a 9:16 Reel.
usage: python cutreel.py <spec.json>
spec: {"source": id, "name": str, "keep": [[a,b],...] chronological source-timeline ranges,
       "order": [i,...] order of keep segments (default chronological), "tag": "b2"}
Writes <tag>-snapshot-start.json, <tag>-after-cut.json and <tag>-map.json ([src_a, src_b, new_start] per segment)."""
import json, sys, time
from ed import call
SP = json.load(open(sys.argv[1])); TAG = SP["tag"]
if call("appState")["screen"] != "home": call("closeProject")
d = call("duplicateProject", {"id": SP["source"]}); pid = d["id"]
call("renameProject", {"id": pid, "name": SP["name"]}); call("openProject", {"id": pid})
print("project", pid, SP["name"])
rs = call("rippleState")
call("setRippleTiers", {"tier1": True, "tier2": True})
E = lambda: call("elements", {"limit": 1000})["elements"]
els = E(); json.dump({"project": pid, "ripple": rs, "elements": els}, open(f"{TAG}-snapshot-start.json", "w"), ensure_ascii=False)
main_id = next(t["id"] for t in call("tracks")["tracks"] if t["type"] == "video")
ismain = lambda x: x["trackId"] == main_id
# cut points on quiet spots
mains = [x for x in els if ismain(x)]
def quiet(t):
    c = next((x for x in mains if x["startTime"] <= t < x["endTime"]), None)
    if not c: return t
    q = call("quietPoint", {"id": c["id"], "seconds": t, "window": SP.get("window", 0.05)})
    return q["seconds"] if q.get("ok") else t
END = max(x["endTime"] for x in mains)
keep = []
for a, b in SP["keep"]:
    keep.append([quiet(a) if a > 0.05 else 0.0, quiet(b) if b < END - 0.05 else END])
print("keep", [[round(a, 3), round(b, 3)] for a, b in keep])
drops = []; prev = 0.0
for a, b in keep:
    if a - prev > 0.02: drops.append((prev, a))
    prev = b
if END - prev > 0.02: drops.append((prev, END))
cuts = sorted({t for r in keep for t in r if 0.02 < t < END - 0.02})
inside = lambda x: any(x["startTime"] < b - 0.04 and x["endTime"] > a + 0.04 for a, b in keep)
# delete captions (text overlays), long audio beds (music), and anything outside the kept ranges
dels = [x for x in els if not ismain(x) and (x.get("content") == "text" or (x["trackType"] == "audio" and x["endTime"] - x["startTime"] > 20) or not inside(x))]
for i, x in enumerate(dels): call("selectById", {"id": x["id"], "addToSelection": i > 0})
if dels: call("delete")
print("deleted", len(dels), "overlay/audio elements")
# overlays crossing a cut: split, then drop the outside slivers
for x in E():
    if ismain(x): continue
    ts = [c for c in cuts if x["startTime"] + 0.04 < c < x["endTime"] - 0.04]
    if ts: call("splitAt", {"id": x["id"], "times": ts})
dead = [x for x in E() if not ismain(x) and (any(a - 0.04 <= x["startTime"] and x["endTime"] <= b + 0.04 for a, b in drops) or (x["trackType"] == "overlay" and x["endTime"] - x["startTime"] < 0.25))]
for i, x in enumerate(dead): call("selectById", {"id": x["id"], "addToSelection": i > 0})
if dead: call("delete")
for c in cuts:
    m = next((x for x in E() if ismain(x) and x["startTime"] + 0.02 < c < x["endTime"] - 0.02), None)
    if m: call("splitAt", {"id": m["id"], "times": [c]})
for a, b in reversed(drops):
    m = [x for x in E() if ismain(x) and x["startTime"] >= a - 0.04 and x["endTime"] <= b + 0.04]
    for i, x in enumerate(m): call("selectById", {"id": x["id"], "addToSelection": i > 0})
    if m: call("delete")
# segment map before reorder
segs = []; t = 0.0
mains = sorted([x for x in E() if ismain(x)], key=lambda x: x["startTime"])
for a, b in keep:
    n = round((b - a) / 1, 3)
    segs.append({"a": a, "b": b, "start": None})
# compute new starts from main clips: segments are contiguous runs; use cumulative durations measured on the timeline
bounds = [0.0]
# timeline length of each segment = sum of main clips whose source-timeline origin lies inside; approximate with b-a
for s in segs:
    s["start"] = bounds[-1]; bounds.append(bounds[-1] + (s["b"] - s["a"]))
order = SP.get("order") or list(range(len(segs)))
if order != list(range(len(segs))):
    # clips per segment by timeline span
    groups = []
    for s in segs:
        groups.append([x["id"] for x in mains if s["start"] - 0.04 <= x["startTime"] and x["endTime"] <= s["start"] + (s["b"] - s["a"]) + 0.04])
    pos = 0
    for gi in order:
        for cid in groups[gi]:
            call("reorderClip", {"id": cid, "position": pos}); pos += 1
    t = 0.0
    for gi in order:
        segs[gi]["start"] = t; t += segs[gi]["b"] - segs[gi]["a"]
call("setCanvas", {"aspect": "9:16"})
call("setRippleTiers", {"tier1": rs["tier1RippleEnabled"], "tier2": rs["tier2RippleEnabled"]})
els = E(); json.dump(els, open(f"{TAG}-after-cut.json", "w"), ensure_ascii=False)
m = [[s["a"], s["b"], round(s["start"], 3)] for s in segs]
json.dump({"project": pid, "segments": m}, open(f"{TAG}-map.json", "w"))
mains = sorted([x for x in els if ismain(x)], key=lambda x: x["startTime"])
print("segments", m)
print("length", round(mains[-1]["endTime"], 2), "main clips", len(mains), "others", len(els) - len(mains))
for x in sorted(els, key=lambda x: (x["trackId"], x["startTime"])):
    if not ismain(x): print(" ", x["trackType"], x.get("content"), round(x["startTime"], 2), round(x["endTime"], 2))
