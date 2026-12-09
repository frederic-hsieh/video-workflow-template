"""Minimal client (session id cached in ~/.config/edits/session; delete it after Edits restarts) for Edits for Mac's local MCP server (127.0.0.1:19501). Token from ~/.config/edits/token.
usage: python edits_mcp.py tools | call <tool> '<json args>'"""
import json, sys, os, urllib.request
URL = "http://127.0.0.1:19501/mcp"
TOK = open(os.path.expanduser("~/.config/edits/token")).read().strip()
SID_F = os.path.expanduser("~/.config/edits/session")

def post(msg, sid=None):
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "Authorization": f"Bearer {TOK}", "MCP-Protocol-Version": "2025-06-18"}
    if sid: h["Mcp-Session-Id"] = sid
    r = urllib.request.urlopen(urllib.request.Request(URL, json.dumps(msg).encode(), h), timeout=120)
    body = r.read().decode()
    sid = r.headers.get("Mcp-Session-Id") or sid
    if body.lstrip().startswith(("event:", "data:")):
        body = "\n".join(l[5:].strip() for l in body.splitlines() if l.startswith("data:"))
    return (json.loads(body) if body.strip() else None), sid

def session():
    if os.path.exists(SID_F):
        return open(SID_F).read().strip()
    _, sid = post({"jsonrpc": "2.0", "id": 0, "method": "initialize", "params": {"protocolVersion": "2025-06-18",
                   "capabilities": {}, "clientInfo": {"name": "claude-code-reels", "version": "1"}}})
    post({"jsonrpc": "2.0", "method": "notifications/initialized"}, sid)
    open(SID_F, "w").write(sid or ""); os.chmod(SID_F, 0o600)
    return sid

def rpc(method, params=None):
    sid = session()
    try:
        res, _ = post({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}, sid)
    except urllib.error.HTTPError as e:
        if e.code in (400, 404) and os.path.exists(SID_F):   # stale session: start over once
            os.remove(SID_F); res, _ = post({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}, session())
        else:
            raise SystemExit(f"HTTP {e.code}: {e.read().decode()[:500]}")
    return res

if __name__ == "__main__":
    if sys.argv[1] == "tools":
        for t in rpc("tools/list")["result"]["tools"]:
            print(f"{t['name']}: {(t.get('description') or '')[:150]}")
    elif sys.argv[1] == "schema":
        for t in rpc("tools/list")["result"]["tools"]:
            if t["name"] == sys.argv[2]: print(json.dumps(t, indent=1)[:4000])
    else:
        print(json.dumps(rpc("tools/call", {"name": sys.argv[2], "arguments": json.loads(sys.argv[3] if len(sys.argv) > 3 else "{}")}), ensure_ascii=False, indent=1)[:6000])
