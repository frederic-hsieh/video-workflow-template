"""Add caption lines to the open Edits project in your caption style (edits-app/scripts/style.json).
usage: python reelcap.py <spec.json> [--add]
spec: {"segments": [[src_start, src_end, new_start], ...], "lines_file": "lines.txt",
       "top": [[a, b], ...] (timeline ranges with content on top), "y_top": 0.34, "y": 0.75, "extra": [[s,e,text],...]}"""
import json, sys
from ed import call
SP = json.load(open(sys.argv[1]))
import os
ST = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "edits-app", "scripts", "style.json")))
src = []
for l in open(SP["lines_file"]):
    p = l.split(None, 2)
    if len(p) == 3: src.append((float(p[0]), float(p[1]), p[2].strip()))
lines = []
for a, b, n in SP["segments"]:
    for s, e, t in src:
        if s >= a - 0.12 and e <= b + 0.12 and t:
            lines.append({"start": n + max(s, a) - a, "end": n + min(e, b) - a, "text": t})
for s, e, t in SP.get("extra", []): lines.append({"start": s, "end": e, "text": t})
for t in SP.get("drop", []): lines = [o for o in lines if o["text"] != t]
fix = SP.get("fix", {})
for o in lines: o["text"] = fix.get(o["text"], o["text"])
lines.sort(key=lambda o: o["start"])
END = max(x["endTime"] for x in call("elements", {"limit": 1000})["elements"] if x["trackType"] in ("video",) or x["trackId"] == SP.get("main"))
GAP = 2 / 30
TOP = SP.get("top", [])
for i, o in enumerate(lines):
    nxt = lines[i + 1]["start"] if i + 1 < len(lines) else END
    o["end"] = min(max(o["end"] + 0.2, o["start"] + 0.6), nxt - GAP, END)
    for a, b in TOP:
        for edge in (a, b):
            if o["start"] < edge - 0.05 < o["end"] and edge - o["start"] > 0.5: o["end"] = edge - GAP
    o["start"], o["end"] = round(o["start"], 3), round(o["end"], 3)
ypos = lambda o: SP.get("y_top", 0.34) if any(a - 0.05 <= o["start"] < b for a, b in TOP) else SP.get("y", 0.75)
for o in lines: print(f'{o["start"]:6.2f}-{o["end"]:6.2f} y{ypos(o)} {o["text"]}')
if "--add" not in sys.argv: sys.exit()
ids = []
for o in lines:
    r = call("addText", {"text": o["text"], "atSeconds": o["start"], "duration": round(o["end"] - o["start"], 3)})
    tid = r.get("id") or r.get("elementId")
    ok = [call("setTextFont", {"id": tid, "family": ST["fontFamily"]}).get("ok"),
          call("setTextStyle", {"id": tid, "size": SP.get("size", round(ST["fontSize"] / 3, 2)), "color": ST["textColor"], "alignment": "center", "boxWidth": SP.get("boxWidth", 0.92)}).get("ok"),
          call("setTextPosition", {"id": tid, "x": 0.5, "y": ypos(o)}).get("ok"),
          call("setEmphasis", {"id": tid, "style": ST["emphasisStyle"]}).get("ok"),
          call("setTextAnimation", {"id": tid, "animation": ST["animation"]}).get("ok")]
    if not all(ok): print("style issue", o["text"], ok)
    ids.append(tid)
tr = call("tracks")["tracks"]
lanes = {e["trackId"] for e in call("elements", {"limit": 1000})["elements"] if e["id"] in ids}
idx = [i for i, t in enumerate(tr) if t["id"] in lanes]
if len(idx) > 1:
    for tid in ids: call("moveToLayer", {"id": tid, "toLayer": idx[0]})
els = call("elements", {"limit": 1000})["elements"]
print("added", len(ids), "captions on", len({e["trackId"] for e in els if e["id"] in ids}), "lane(s)")
json.dump(ids, open(SP.get("ids_out", "caption-ids.json"), "w"))
