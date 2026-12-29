#!/usr/bin/env python3
"""Where the pointer search missed or mismatched, anchors read off the capture by eye."""
import json
B = __import__("os").path.expanduser("~/work/micro-cad")
d = json.load(open(B + "/anchors-found.json"))
hand = [[51.1, 1620], [54.6, 1656], [56.3, 1692], [58.7, 1714], [60.1, 1727], [61.3, 1770], [63.6, 1805], [64.5, 1850],
        [192.9, 4850], [195.9, 4895], [198.4, 4972], [201.0, 4996], [203.0, 5016], [206.0, 5106]]
keep = [a for a in d["anchors"] if not (50.5 < a[0] < 66 or 189.5 < a[0] < 208)]
d["anchors"] = sorted(keep + hand)
assert all(a[1] < b[1] for a, b in zip(d["anchors"], d["anchors"][1:]))
json.dump(d, open(B + "/anchors.json", "w"))
