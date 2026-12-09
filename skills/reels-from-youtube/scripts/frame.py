"""9:16 framing for the open project: autoReframe the A-roll, explainer overlays on top, the speaker below them.
usage: python frame.py [--no-auto]   prints the top ranges (JSON) for the caption step"""
import json, sys, time
from ed import call
if "--no-auto" not in sys.argv:
    r = call("autoReframe", {"subject": "largestFace", "motion": "static", "wideShotPolicy": "crop"})
    while r.get("status") == "running": r = call("jobStatus", {"id": r["jobId"]})
    print("autoReframe", r.get("ok"), len(r.get("results", [])))
els = call("elements", {"limit": 1000})["elements"]
main_id = next(t["id"] for t in call("tracks")["tracks"] if t["type"] == "video")
ovs = sorted([x for x in els if x["trackType"] == "overlay" and x.get("content") == "video"], key=lambda x: x["startTime"])
top = []
for x in ovs:
    if top and x["startTime"] - top[-1][1] < 0.3: top[-1][1] = max(top[-1][1], x["endTime"])
    else: top.append([x["startTime"], x["endTime"]])
H = 810 / 2560
items = [{"id": x["id"], "x": 0.5, "y": H / 2, "scale": 1} for x in ovs]
for x in els:
    if x["trackId"] == main_id and any(a - 0.05 <= x["startTime"] and x["endTime"] <= b + 0.05 for a, b in top):
        t = call("getTransform", {"id": x["id"]}); items.append({"id": x["id"], "x": t["x"], "y": 0.68, "scale": t["scale"]})
    elif x["trackId"] == main_id and any(x["startTime"] < b - 0.1 and x["endTime"] > a + 0.1 for a, b in top):
        print("WARN main clip crosses a top range edge", round(x["startTime"], 2), round(x["endTime"], 2))
if items: print("setTransforms", call("setTransforms", {"items": json.dumps(items)}).get("ok"), len(items))
print(json.dumps([[round(a, 3), round(b, 3)] for a, b in top]))
