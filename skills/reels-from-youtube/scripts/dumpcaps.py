"""Write the open-or-given project's caption elements as 'start end text' lines. usage: dumpcaps.py <project id> <out>"""
import sys
from ed import call
if call("appState")["screen"] != "home": call("closeProject")
call("openProject", {"id": sys.argv[1]})
els = call("elements", {"limit": 1000})["elements"]
tx = sorted([x for x in els if x.get("content") == "text"], key=lambda x: x["startTime"])
with open(sys.argv[2], "w") as f:
    for x in tx:
        g = call("getElement", {"id": x["id"]})
        f.write(f'{x["startTime"]:8.3f} {x["endTime"]:8.3f} {g["text"].replace(chr(10), " ")}\n')
print(len(tx)); call("closeProject")
