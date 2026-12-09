r"""Read and write Obsidian Excalidraw drawings in the plugin's markdown format (`*.excalidraw.md`).

The plugin (obsidian-excalidraw-plugin 2.x) keeps the scene as JSON in a `## Drawing` block, either as plain
```json or as ```compressed-json (LZString base64, split into 256-character lines). The plugin usually compresses
on save, so readers must handle both. Text labels also live in `## Text Elements` as "<text> ^<id>"; the plugin
only recognises ids of exactly 8 characters (regex /\s\^(.{8})[\n]+/), so every text element needs an 8-char id.

  load(path) -> scene dict        works for .excalidraw (plain JSON) and .excalidraw.md (json or compressed-json)
  save_md(scene, path)            writes .excalidraw.md with an uncompressed ```json block; the plugin compresses it
                                  on its next save. Close the drawing in Obsidian first, or it may write its own
                                  copy back over yours.
"""
import json
import re
import secrets
import string
from pathlib import Path

FRONTMATTER = "\n".join([
    "---", "", "excalidraw-plugin: parsed", "tags: [excalidraw]", "", "---",
    "==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== You can decompress Drawing data "
    "with the command palette: 'Decompress current Excalidraw file'. For more info check in plugin settings under 'Saving'",
    "", ""])

_KEY = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/="


def _decompress_from_base64(data: str) -> str:
    """Python port of LZString.decompressFromBase64."""
    if not data:
        return ""
    rev = {c: i for i, c in enumerate(_KEY)}
    length, reset_value = len(data), 32
    get_next = lambda i: rev[data[i]]
    dictionary = {0: 0, 1: 1, 2: 2}
    enlarge_in, dict_size, num_bits = 4, 4, 3
    result = []
    val, position, index = get_next(0), reset_value, 1

    def read_bits(n):
        nonlocal val, position, index
        bits, power, maxpower = 0, 1, 1 << n
        while power != maxpower:
            resb = val & position
            position >>= 1
            if position == 0:
                position = reset_value
                val = get_next(index) if index < length else 0
                index += 1
            bits |= (1 if resb > 0 else 0) * power
            power <<= 1
        return bits

    nxt = read_bits(2)
    if nxt == 0:
        c = chr(read_bits(8))
    elif nxt == 1:
        c = chr(read_bits(16))
    else:
        return ""
    dictionary[3] = c
    w = c
    result.append(c)
    while True:
        if index > length:
            return ""
        c = read_bits(num_bits)
        if c == 0:
            dictionary[dict_size] = chr(read_bits(8)); dict_size += 1; c = dict_size - 1; enlarge_in -= 1
        elif c == 1:
            dictionary[dict_size] = chr(read_bits(16)); dict_size += 1; c = dict_size - 1; enlarge_in -= 1
        elif c == 2:
            return "".join(result)
        if enlarge_in == 0:
            enlarge_in = 1 << num_bits; num_bits += 1
        if c in dictionary:
            entry = dictionary[c]
        elif c == dict_size:
            entry = w + w[0]
        else:
            return ""
        result.append(entry)
        dictionary[dict_size] = w + entry[0]; dict_size += 1; enlarge_in -= 1
        w = entry
        if enlarge_in == 0:
            enlarge_in = 1 << num_bits; num_bits += 1


def load(path) -> dict:
    text = Path(path).read_text()
    if not str(path).endswith(".md"):
        return json.loads(text)
    m = re.search(r"\n##? Drawing\n[^`]*```compressed-json\n([\s\S]*?)```", text)
    if m:
        return json.loads(_decompress_from_base64(m.group(1).replace("\n", "").replace("\r", "")))
    m = re.search(r"\n##? Drawing\n[^`]*```json\n([\s\S]*?)```", text)
    if not m:
        raise ValueError(f"no ## Drawing block in {path}")
    return json.loads(m.group(1))


def _new_id(taken):
    alphabet = string.ascii_letters + string.digits
    while True:
        i = "".join(secrets.choice(alphabet) for _ in range(8))
        if i not in taken:
            return i


def fix_text_ids(scene: dict) -> dict:
    """Give every text element an 8-character id, updating every reference to it. Returns {old: new}."""
    els = scene["elements"]
    taken = {e["id"] for e in els}
    remap = {}
    for e in els:
        if e["type"] == "text" and len(e["id"]) != 8:
            remap[e["id"]] = _new_id(taken); taken.add(remap[e["id"]])
    for e in els:
        if e["id"] in remap:
            e["id"] = remap[e["id"]]
        if e.get("containerId") in remap:
            e["containerId"] = remap[e["containerId"]]
        for b in e.get("boundElements") or []:
            if b.get("id") in remap:
                b["id"] = remap[b["id"]]
        for k in ("startBinding", "endBinding"):
            if e.get(k) and e[k].get("elementId") in remap:
                e[k]["elementId"] = remap[e[k]["elementId"]]
    return remap


def save_md(scene: dict, path) -> None:
    fix_text_ids(scene)
    out = "# Excalidraw Data\n\n## Text Elements\n"
    for e in scene["elements"]:
        if e["type"] == "text" and not e.get("isDeleted"):
            out += f"{e.get('rawText') or e.get('originalText') or e['text']} ^{e['id']}\n\n"
    out += "%%\n## Drawing\n```json\n" + json.dumps(scene, indent="\t", ensure_ascii=False) + "\n```\n%%"
    Path(path).write_text(FRONTMATTER + out)
