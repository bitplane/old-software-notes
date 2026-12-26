"""Run named sections of the bCAD rehearsed input sequence."""
import sys
from pathlib import Path
from time import monotonic
import bc
from actions import ACTIONS, SAVE

if __name__ == "__main__":
    for name in sys.argv[1:]:
        started = monotonic()
        bc.do(*(SAVE if name == "save" else ACTIONS[name]))
        bc.shot(name)
        print(name, f"{monotonic() - started:.2f}s", flush=True)
