#!/usr/bin/env python3
"""Camera moves changed after the take (the camera is only the edit's).  Reads cues-as-recorded.json."""
import json
B = __import__("os").path.expanduser("~/work/micro-cad")
d = json.load(open(B + "/cues-as-recorded.json"))
c = {x["id"]: x for x in d["cues"]}
def drag(cue, n):
    return [t for t, k, a in d["log"] if k == cue and a.startswith("g:")][n]
c["check"]["cams"] = [[c["check"]["start"], "full"], [drag("check", 1), "tall"]]
c["deck"]["cams"] = [[drag("deck", 1), "low"]]
c["end"]["cams"].append([drag("end", 1), "rack"])
c["end2"]["cams"] = [[c["end2"]["start"], "full"], [c["end2"]["end"] - 1.6, "rack"]]
json.dump(d, open(B + "/cues.json", "w"), indent=1)
