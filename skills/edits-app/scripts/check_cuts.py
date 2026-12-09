# Find (and optionally fix) black frames at cuts in the open Edits project.
# Cause: at a non-1x speed Edits can leave a gap of a few ms between clips; if it covers a frame instant, that frame
# renders black. Extending by a few ms is snapped away; trimming the clip BEFORE the cut by one source frame realigns
# it (removes 33 ms of trailing pause). After a fix the ripple can move the problem to the next cut, so it loops.
# usage: python3 check_cuts.py [<project id>] [--fix]   (needs Pillow)
# --fix trims one frame off the end of the clip before each dark cut. Check that frame is pause, not the tail of a
# word: if the speech is still fading there, extend that clip by one frame instead (trimClip end, delta -0.0334),
# which worked when the next source frame was silence.
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_mcp as e
from PIL import Image, ImageStat
def call(n, a=None):
    r = e.rpc("tools/call", {"name": n, "arguments": a or {}}); return json.loads(r["result"]["content"][0]["text"])
def luma(ts):
    out = []
    for i in range(0, len(ts), 100):
        chunk = ts[i:i + 100]
        r = e.rpc("tools/call", {"name": "frameSheet", "arguments": {"times": ",".join(f"{t:.4f}" for t in chunk), "columns": len(chunk), "cellWidth": 40}})
        p = [json.loads(x["text"])["path"] for x in r["result"]["content"] if x["type"] == "text"][0]
        im = Image.open(p).convert("L"); W = im.width // len(chunk)
        out += [ImageStat.Stat(im.crop((k * W, 20, (k + 1) * W, im.height))).mean[0] for k in range(len(chunk))]
    return out
args = [a for a in sys.argv[1:] if not a.startswith("--")]
if args:                                   # a project id: open it; without one, use the project open in the editor
    call("closeProject"); call("openProject", {"id": args[0]})
elif call("appState").get("screen") != "editor":
    sys.exit("open a project in Edits or pass its id")
def dark_cuts():
    cs = call("clips")["clips"]; bad = []
    for prev, c in zip(cs, cs[1:]):
        ts = sorted({round(k / 60, 4) for k in range(int((c["startTime"] - 0.1) * 60), int((c["startTime"] + 0.1) * 60) + 1)})
        if min(luma(ts)) < 30: bad.append(prev)
    return bad
for rnd in range(6):
    bad = dark_cuts()
    print(f"round {rnd}: dark cuts after clips", [round(b["endTime"], 3) for b in bad])
    if not bad or "--fix" not in sys.argv: break
    for b in bad: call("trimClip", {"id": b["id"], "side": "end", "delta": 0.0334})
dur = call("state")["duration"]
print("black frames at any 30 fps instant:", [round(t, 3) for t, v in zip([k / 30 for k in range(int(dur * 30))], luma([k / 30 for k in range(int(dur * 30))])) if v < 30])
