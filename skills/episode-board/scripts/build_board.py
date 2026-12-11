#!/usr/bin/env python3
"""Build an image-first Obsidian Canvas research board for a video episode.

Usage: python3 -I build_board.py <spec.json>

Spec (all paths vault-relative):
{
  "vault": "/abs/path/to/your-vault",
  "out": "Videos/<episode>/1-Episode-board.canvas",
  "notes": "Videos/<episode>/1-Research.md",
  "sources": [{"image": "Videos/<episode>/assets/x.png", "caption": "**one key line**", "url": "https://..."}],
  "show":    [{"image": "Videos/<episode>/assets/y.png", "caption": "Chart: ...", "url": "optional"}],
  "points":  ["Hook", {"title": "What it is", "line": "key line", "cards": [{"image": "..."}, {"text": "..."}]}]
}
Captions are one line. Details belong in the notes file, not on the board.
"""
import json, os, struct, sys

def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"not a PNG: {path}")
    return struct.unpack(">II", head[16:24])

spec = json.load(open(sys.argv[1]))
V = spec["vault"]
nodes, edges = [], []
groups = []

def text(id, x, y, w, h, t, color=None):
    n = {"id": id, "type": "text", "x": x, "y": y, "width": w, "height": h, "text": t}
    if color: n["color"] = color
    nodes.append(n)

def image(id, x, y, w, path):
    iw, ih = png_size(os.path.join(V, path))
    h = round(w * ih / iw)
    nodes.append({"id": id, "type": "file", "x": x, "y": y, "width": w, "height": h, "file": path})
    return h

def group(id, x, y, w, h, label, color=None):
    g = {"id": id, "type": "group", "x": x, "y": y, "width": w, "height": h, "label": label}
    if color: g["color"] = color
    groups.append(g)

def caption(item):
    c = item["caption"]
    return f"{c} · [open]({item['url']})" if item.get("url") else c

CAP = 64  # one-line caption height
PAD, GAP = 40, 32

def grid(items, prefix, x0, y0, cols, w):
    """Lay out image + caption cells; return (width, height) of the block."""
    y, row_h, maxw = y0, 0, 0
    for i, it in enumerate(items):
        col = i % cols
        if col == 0 and i:
            y += row_h + GAP; row_h = 0
        x = x0 + col * (w + GAP)
        h = image(f"{prefix}{i}-img", x, y, w, it["image"])
        text(f"{prefix}{i}", x, y + h + 8, w, CAP, caption(it))
        row_h = max(row_h, h + 8 + CAP)
        maxw = max(maxw, x + w - x0)
    return maxw, y + row_h - y0

# Sources (left)
sw, sh = grid(spec["sources"], "s", PAD, 80, 3, 420)
group("g-sources", 0, 0, sw + 2 * PAD, sh + 120, "Sources", "5")

# Things to show (middle)
TX = sw + 2 * PAD + 80
tw, th = grid(spec["show"], "t", TX + PAD, 80, 2, 520)
group("g-show", TX, 0, tw + 2 * PAD, th + 120, "Showcase: what you show or explain on camera", "4")

# Your ideas + sound + notes (right)
RX = TX + tw + 2 * PAD + 80
group("g-ideas", RX, 0, 560, 620, "Your ideas", "3")
text("ideas", RX + PAD, 80, 300, CAP, "Drop links, photos, thoughts here.")
group("g-sound", RX, 680, 560, 220, "Sound")
text("music", RX + PAD, 760, 300, CAP, spec.get("music_label", "Music: you pick."))
notes = spec.get("notes")
if notes:
    name = os.path.splitext(os.path.basename(notes))[0]
    text("notes", RX, 960, 560, CAP, f"Details and open questions: [[{notes}|{name}]]")

# Talking points (bottom)
PY = max(sh, th) + 200
pts = spec.get("points", [])
PW = 300
prev = None
low = 0
for i, p in enumerate(pts):
    # A point is a title string, or {"title", "line", "cards": [{"image"} or {"text"}]}.
    p = p if isinstance(p, dict) else {"title": p}
    id, x = f"p{i}", PAD + i * (PW + GAP)
    head = f"## {i + 1}. {p['title']}" + (f"\n{p['line']}" if p.get("line") else "")
    text(id, x, PY + 80, PW, 200, head, "6")
    y = PY + 80 + 200 + 16
    for j, c in enumerate(p.get("cards", [])):
        if "image" in c:
            y += image(f"{id}c{j}", x, y, PW, c["image"]) + 12
        else:
            text(f"{id}c{j}", x, y, PW, c.get("h", 120), c["text"]); y += c.get("h", 120) + 12
    low = max(low, y)
    if prev:
        edges.append({"id": f"e{i}", "fromNode": prev, "fromSide": "right", "toNode": id, "toSide": "left"})
    prev = id
if pts:
    group("g-points", 0, PY, 2 * PAD + len(pts) * (PW + GAP) - GAP, max(320, low - PY + PAD), "Talking points: drag cards under each point", "6")

out = os.path.join(V, spec["out"])
os.makedirs(os.path.dirname(out), exist_ok=True)
generated = groups + nodes
ours = {n["id"] for n in generated} | {e["id"] for e in edges}
kept_nodes, kept_edges = [], []
if os.path.exists(out):
    # Keep anything the creator added (any id this builder doesn't produce), and their moves of our cards.
    old = json.load(open(out))
    old_by_id = {n["id"]: n for n in old.get("nodes", [])}
    for n in generated:
        o = old_by_id.get(n["id"])
        if o and n["type"] != "group":
            n["x"], n["y"] = o["x"], o["y"]
    kept_nodes = [n for n in old.get("nodes", []) if n["id"] not in ours]
    kept_edges = [e for e in old.get("edges", []) if e["id"] not in ours]
with open(out, "w") as f:
    json.dump({"nodes": generated + kept_nodes, "edges": edges + kept_edges}, f, ensure_ascii=False, indent=1)
print(f"wrote {out}: {len(generated)} generated nodes, kept {len(kept_nodes)} nodes and {len(kept_edges)} edges of yours")
