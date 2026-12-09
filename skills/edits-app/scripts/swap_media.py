# Swap a re-rendered media file under every clip of an Edits project, on a duplicate, keeping the existing edit intact.
# replaceElementMedia resets each clip's source window to 0, so every clip is slipped back and its sound settings
# restored, then clips, audio items and captions are compared with the original project.
# usage: python3 swap_media.py <source project id> <file inside Edits' sandbox> "<new project name>"
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edits_mcp as e
def call(n, a=None):
    r = e.rpc("tools/call", {"name": n, "arguments": a or {}}); return json.loads(r["result"]["content"][0]["text"])
src_id, path, name = sys.argv[1], sys.argv[2], sys.argv[3]
call("closeProject"); call("openProject", {"id": src_id})
ref = {c["id"]: c for c in call("clips")["clips"]}; snd = {i: call("getSound", {"id": i}) for i in ref}
els = call("elements", {})["elements"]
aud_ref = [(round(x["startTime"], 2), x.get("title")) for x in els if x["trackType"] == "audio"]
cap_ref = [(round(x["startTime"], 2), x.get("text", "")[:12]) for x in els if x["trackType"] == "overlay"]
call("closeProject")
nid = call("duplicateProject", {"id": src_id})["id"]; call("renameProject", {"id": nid, "name": name})
call("openProject", {"id": nid})
for i, c in ref.items():
    call("replaceElementMedia", {"id": i, "path": path}); time.sleep(0.4)
    call("slipClip", {"id": i, "deltaSeconds": c["sourceInPoint"]})
    s0, s1 = snd[i], call("getSound", {"id": i})
    if (s1.get("volumeDb"), s1.get("reduceNoise")) != (s0.get("volumeDb"), s0.get("reduceNoise")):
        call("setSound", {"id": i, "volumeDb": s0["volumeDb"], "reduceNoise": s0["reduceNoise"], "enhanceVoice": s0["enhanceVoice"]})
ok = True
for a in call("clips")["clips"]:
    c = ref[a["id"]]; s = call("getSound", {"id": a["id"]})
    d = max(abs(a[k] - c[k]) for k in ("sourceInPoint", "sourceOutPoint", "startTime", "endTime"))
    good = d < 0.04 and (s.get("volumeDb"), s.get("reduceNoise")) == (snd[a["id"]].get("volumeDb"), snd[a["id"]].get("reduceNoise"))
    ok &= good
    if not good: print("MISMATCH", a["id"][:8], a, s)
els = call("elements", {})["elements"]
print("clips match:", ok,
      "| audio same:", [(round(x["startTime"], 2), x.get("title")) for x in els if x["trackType"] == "audio"] == aud_ref,
      "| captions same:", [(round(x["startTime"], 2), x.get("text", "")[:12]) for x in els if x["trackType"] == "overlay"] == cap_ref,
      "| PROJECT", nid)
