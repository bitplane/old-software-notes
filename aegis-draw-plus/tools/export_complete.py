import sys
from pathlib import Path

kind, path = sys.argv[1:]
data = Path(path).read_bytes()
if kind == "iff":
    complete = data[:4] == b"FORM" and data[8:12] == b"ILBM"
    complete = complete and int.from_bytes(data[4:8], "big") == len(data) - 8
else:
    complete = data.endswith(b"SP;PU;\n")
sys.exit(not complete)
