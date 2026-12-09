"""Render an approximate HTML preview of an Obsidian Canvas (screenshot it with render_preview.mjs)."""
import json, html, re, sys
# Usage: python3 -I preview_board.py <vault> <canvas, vault-relative> <out.html>
V, C = sys.argv[1], sys.argv[1] + "/" + sys.argv[2]
d = json.load(open(C))
COL = {"1": "#e93147", "3": "#e0ac00", "4": "#08b94e", "5": "#00bfbc", "6": "#a882ff", None: "#888888"}
xs = [n["x"] for n in d["nodes"]]; ys = [n["y"] for n in d["nodes"]]
X0, Y0 = min(xs) - 40, min(ys) - 60
W = max(n["x"] + n["width"] for n in d["nodes"]) - X0 + 40
H = max(n["y"] + n["height"] for n in d["nodes"]) - Y0 + 40
def md(t):
    out = []
    for line in t.split("\n"):
        l = html.escape(line)
        l = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", l)
        l = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a>\1</a>', l)
        l = re.sub(r"\*(.+?)\*", r"<i>\1</i>", l)
        l = re.sub(r"`(.+?)`", r"<code>\1</code>", l)
        if l.startswith("## "): l = f"<h2>{l[3:]}</h2>"
        elif l.startswith("### "): l = f"<h3>{l[4:]}</h3>"
        elif l.startswith("- "): l = f"<li>{l[2:]}</li>"
        elif not l: l = "<div style='height:8px'></div>"
        else: l = f"<p>{l}</p>"
        out.append(l)
    return "".join(out)
parts = []
for n in d["nodes"]:
    x, y, w, h = n["x"] - X0, n["y"] - Y0, n["width"], n["height"]
    c = COL.get(n.get("color"))
    if n["type"] == "group":
        parts.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;border:2px solid {c}55;background:{c}10;border-radius:12px"><div style="position:absolute;top:-34px;left:0;font:600 22px sans-serif;color:#ddd">{html.escape(n["label"])}</div></div>')
for n in d["nodes"]:
    x, y, w, h = n["x"] - X0, n["y"] - Y0, n["width"], n["height"]
    c = COL.get(n.get("color"))
    if n["type"] == "file":
        parts.append(f'<img src="file://{V}/{n["file"]}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:contain;border-radius:8px;border:1px solid #444">')
    elif n["type"] == "text":
        bc = c if n.get("color") else "#555"
        parts.append(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:hidden;background:#262626;border:2px solid {bc};border-radius:8px;padding:12px 16px;box-sizing:border-box;color:#dcddde;font:15px/1.45 -apple-system,sans-serif">{md(n["text"])}</div>')
open(sys.argv[3], "w").write(f'<!doctype html><meta charset=utf-8><style>h2{{margin:0 0 6px;font-size:22px}}h3{{margin:0 0 4px;font-size:18px}}p,li{{margin:0}}li{{margin-left:18px}}a{{color:#a882ff;text-decoration:underline}}code{{background:#333;padding:0 4px}}</style><body style="margin:0;background:#1e1e1e;width:{W}px;height:{H}px;position:relative">{"".join(parts)}</body>')
print(W, H)
