# Audit the main track of the open Edits project: what each clip plays, what changed in source coverage since a
# snapshot, and how loud each clip plays. Written after a media swap picked clips by time window (camera clips ended
# up playing the screen recording), a rebuild brought back a part the creator had cut, and one stretch played 8 dB
# louder from a leftover clip volume. Position checks passed in every case.
#
# usage:
#   timeline_audit.py snapshot <file.json>          save every main clip with its media label (do this before a swap,
#                                                    a re-export, a rebuild, or at the end of each turn)
#   timeline_audit.py media                          list main clips grouped into runs of the same media
#   timeline_audit.py diff <file.json> [old=new ...]  source coverage per media: what is gone, what is new since then;
#                                                    old=new treats a re-export with the same timing as the same media
#   timeline_audit.py loudness [label=path ...]      playback loudness per clip (source LUFS + clip volume)
# Media paths: a clip's label is its file name; the script finds it under $EDITS_MEDIA (my-setup.yaml ->
# folders.editor_media). Pass label=path when the same name exists in more than one folder.
import sys, os, json, re, subprocess, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_mcp as e

IMPORTS = os.path.expanduser(os.environ.get("EDITS_MEDIA", "~/Library/Containers/com.burbn.basel.mac/Data/Documents/edits-media"))

def call(n, a=None):
    r = e.rpc("tools/call", {"name": n, "arguments": a or {}}); return json.loads(r["result"]["content"][0]["text"])

def clips():
    out = []
    for c in call("clips", {"limit": 1000})["clips"]:
        g = call("getElement", {"id": c["id"]}); s = call("getSound", {"id": c["id"]})
        out.append(dict(id=c["id"], start=c["startTime"], end=c["endTime"], src_in=c["sourceInPoint"], src_out=c["sourceOutPoint"],
                        label=g.get("label"), volumeDb=s.get("volumeDb", 0.0), muted=g.get("isMuted", False)))
    return out

def merge(iv):
    m = []
    for a, b in sorted(iv):
        if m and a <= m[-1][1] + 0.05: m[-1][1] = max(m[-1][1], b)
        else: m.append([a, b])
    return m

def minus(iv, cut):
    out = []
    for a, b in iv:
        parts = [[a, b]]
        for x, y in cut:
            parts = [p for q in parts for p in ([[q[0], min(q[1], x)]] if q[0] < x else []) + ([[max(q[0], y), q[1]]] if q[1] > y else [])]
        out += parts
    return [p for p in out if p[1] - p[0] > 0.1]

def coverage(cl):
    by = {}
    for c in cl: by.setdefault(c["label"], []).append([c["src_in"], c["src_out"]])
    return {k: merge(v) for k, v in by.items()}

def media_path(label, given):
    if label in given: return given[label]
    hits = [os.path.join(r, label) for r, _, fs in os.walk(IMPORTS) if label in fs]
    if len(hits) != 1: raise SystemExit(f"{label}: {len(hits)} files under $EDITS_MEDIA; pass {label}=<path>")
    return hits[0]

def lufs(path, a, b):
    r = subprocess.run(["ffmpeg", "-nostats", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); return float(m[-1]) if m else None

cmd = sys.argv[1] if len(sys.argv) > 1 else "media"
if cmd == "snapshot":
    json.dump(clips(), open(sys.argv[2], "w"), indent=0); print("saved", sys.argv[2])
elif cmd == "media":
    run = None
    for c in clips() + [None]:
        if c and run and c["label"] == run["label"]: run["end"] = c["end"]; run["n"] += 1; continue
        if run: print(f'{run["start"]:8.2f} - {run["end"]:8.2f}  {run["n"]:3d} clips  {run["label"]}')
        run = dict(c, n=1) if c else None
elif cmd == "diff":
    alias = dict(a.split("=", 1) for a in sys.argv[3:])
    for d in (old_cl := json.load(open(sys.argv[2]))): d["label"] = alias.get(d["label"], d["label"])
    cur = clips()
    for d in cur: d["label"] = alias.get(d["label"], d["label"])
    old, new = coverage(old_cl), coverage(cur)
    for k in sorted(set(old) | set(new), key=str):
        gone, added = minus(old.get(k, []), new.get(k, [])), minus(new.get(k, []), old.get(k, []))
        if gone or added:
            print(k)
            for a, b in gone: print(f"   gone   {a:8.2f} - {b:8.2f}  ({b - a:.2f} s of source)")
            for a, b in added: print(f"   new    {a:8.2f} - {b:8.2f}  ({b - a:.2f} s of source)")
    print("Every 'gone' should be a cut someone made on purpose, every 'new' a restore someone asked for.")
elif cmd == "loudness":
    given = dict(a.split("=", 1) for a in sys.argv[2:])
    rows = []
    for c in clips():
        L = lufs(media_path(c["label"], given), c["src_in"], c["src_out"])
        if L is None or L < -60 or c["muted"]: continue
        rows.append(dict(c, lufs=L, play=L + c["volumeDb"]))
    longs = [r["play"] for r in rows if r["end"] - r["start"] >= 5]
    med = statistics.median(longs) if longs else statistics.median(r["play"] for r in rows)
    for r in rows:
        flag = []
        if abs(r["volumeDb"]) > 3: flag.append(f'clip volume {r["volumeDb"]:+.1f} dB')
        if r["end"] - r["start"] >= 5 and abs(r["play"] - med) > 1.5: flag.append(f'{r["play"] - med:+.1f} LU from median')
        print(f'{r["start"]:8.2f} - {r["end"]:8.2f}  {str(r["label"])[:22]:22s} {r["play"]:6.1f} LUFS  {"; ".join(flag)}')
    for lab in sorted({r["label"] for r in rows}, key=str):
        v = [r["play"] for r in rows if r["label"] == lab and r["end"] - r["start"] >= 5]
        if v: print(f"{lab}: median {statistics.median(v):.1f} LUFS over {len(v)} clips of 5 s or more")
    print(f"median of long clips {med:.1f} LUFS; flagged rows need a fix or a reason")
