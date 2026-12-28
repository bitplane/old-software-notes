#!/usr/bin/env python3
"""Compare the filmed SunsetCAD save against the planned native geometry."""
from collections import Counter
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path
import sys

drawing, sunsetcad = map(Path, sys.argv[1:])
sys.dont_write_bytecode = True
spec = spec_from_file_location("read_ssd", sunsetcad / "tools/read_ssd.py")
reader = module_from_spec(spec)
spec.loader.exec_module(reader)
reference = sunsetcad / "film/plan/rehearsal/DRAINBRD.SSD"
plan = reader.read_ssd(reference.read_bytes())
data = drawing.read_bytes()
take = reader.read_ssd(data)
assert take["active_layer"] == plan["active_layer"] == 0
assert take["layers"][:2] == plan["layers"][:2], take["layers"][:2]


def geometry(result):
    return Counter(json.dumps({key: value for key, value in entity.items() if key != "group"},
                              sort_keys=True) for entity in result["entities"])


expected, observed = map(geometry, (plan, take))
if observed != expected:
    raise SystemExit(f"Missing: {expected - observed}\nUnexpected: {observed - expected}")
for text in (b"CIDER PRESS DRAIN BOARD",
             b"8 x 5 IN   |   15 HOLES, 3/8 IN DIA   |   1-1/2 IN SPACING"):
    assert text in data, text
for fragment in (b"/data/", b"/home/", b"/work/", b"C:\\", b"Z:\\"):
    assert fragment not in data, fragment
print("The 29 entities, label strings, and both used layer settings match the plan.")
