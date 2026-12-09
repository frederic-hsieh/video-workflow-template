import sys, json
import os
# edits-app is installed next to this skill (<skills>/edits-app/scripts)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "edits-app", "scripts"))
from edits_mcp import rpc
def call(name, args=None):
    r = rpc("tools/call", {"name": name, "arguments": args or {}})
    res = r["result"]; txt = res["content"][0]["text"] if res.get("content") else ""
    try: out = json.loads(txt)
    except Exception: out = txt
    if res.get("isError"): raise RuntimeError(f"{name}: {txt[:800]}")
    return out
def sheet(times, cols=None, w=200):
    return call('frameSheet', {'times': ','.join(str(t) for t in times), 'columns': cols or len(times), 'cellWidth': w})['path']
