"""Print the editing pipeline drawing as plain text: boxes, notes, and arrows.

Usage: python3 -I read_pipeline.py "/path/to/Video editing pipeline.excalidraw.md"
Reads the plugin's .excalidraw.md (plain or compressed drawing data, via excalidraw_md.py) or a plain .excalidraw file. Boxes are listed top to bottom, then every
arrow as "from -> to [label]". Free text and yellow notes are listed separately so
your comments are easy to spot.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import excalidraw_md  # noqa: E402

# Default: the example drawing that ships with this repo (skills/edit/scripts -> ../../../examples).
DEFAULT = Path(__file__).resolve().parents[3] / "examples/pipeline.excalidraw"
NOTE_FILLS = {"#fff3bf", "#ffec99", "#ffd43b", "#fab005"}  # Excalidraw yellows
KIND = {"#d0ebff": "skill step", "#e6fcf5": "claude", "#fff4e6": "you", "#fff9db": "checkpoint", "#f3f0ff": "decision"}

path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT
# the Chinese copy beside the original (frame 中文版, customData.role "zh") is a translated copy, not a second pipeline
els = [e for e in excalidraw_md.load(path)["elements"]
       if not e.get("isDeleted") and (e.get("customData") or {}).get("role") != "zh"]
by_id = {e["id"]: e for e in els}
label = {e["containerId"]: e["text"] for e in els if e["type"] == "text" and e.get("containerId")}
# A group box (like rough-cut) has no bound text: use the free text sitting inside its top edge as its name.
for b in els:
    if b["type"] == "rectangle" and b["id"] not in label and b.get("backgroundColor") not in (None, "", "transparent"):
        for t in els:
            if t["type"] == "text" and not t.get("containerId") and b["x"] <= t["x"] <= b["x"] + b["width"] and b["y"] <= t["y"] <= b["y"] + 40:
                label[b["id"]] = t["text"]
shapes = [e for e in els if e["type"] in ("rectangle", "diamond", "ellipse") and e["id"] in label]


def name(eid):
    return label.get(eid, "?").split("\n")[0] if eid else "(unattached)"


print(f"# {path.name}\n\n## Steps (top to bottom)")
notes = []
for e in sorted(shapes, key=lambda e: (round(e["y"] / 40), e["x"])):
    fill = e.get("backgroundColor", "")
    if fill in NOTE_FILLS:
        notes.append(e)
        continue
    kind = KIND.get(fill, fill or "plain")
    print(f"- [{kind}] " + label[e["id"]].replace("\n", " | "))

print("\n## Arrows")
for e in els:
    if e["type"] != "arrow":
        continue
    s = (e.get("startBinding") or {}).get("elementId")
    t = (e.get("endBinding") or {}).get("elementId")
    lab = label.get(e["id"])
    print(f"- {name(s)} -> {name(t)}" + (f"  [{lab}]" if lab else ""))

print("\n## Notes and loose text")
for e in notes:
    print("- NOTE: " + label[e["id"]].replace("\n", " "))
for e in els:
    # title, subtitle and colour legend: customData.role "legend" (ids were title/sub/lgt* before the 8-char id fix)
    legend = (e.get("customData") or {}).get("role") == "legend" or e["id"] in ("title", "sub") or e["id"].startswith("lgt")
    if e["type"] == "text" and not e.get("containerId") and not legend:
        print("- TEXT: " + e["text"].replace("\n", " "))
