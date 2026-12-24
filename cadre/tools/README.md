# Tools for CADRE

We made these while learning the program. They expect a folder `cadre-learn`, and Wine on another machine. `EMU_HOST` is the name of that machine.

| Script | What it does |
|---|---|
| `up`, `sand`, `start`, `mine`, `nap`, `wake`, `stop`, `hidden-display.sh`, `passwd` | the hidden display and the box that Wine runs in |
| `bigstack.py` | copies Wine's 16-bit helper with a larger stack. CADRE itself isn't changed. It crashed less, but not never |
| `calm`, `crashed` | wait for a quiet machine, see whether Wine has given up |
| `m`, `settle`, `shot`, `wins` | mouse and keys, waiting, pictures |
| `g`, `g2`, `g3`, `sheet` | do words of `m` and bring pictures back |
| `openm`, `tour`, `again` | open models again and take pictures. `again` does it without file windows |
| `typein.py`, `T`, `batch` | type a model from a JSON file into the forms, solve and save it. `HAND=1` types at the speed of a person |
| `make.py`, `make-ideas.py` | write those JSON files |
| `spec.py` | is the saved file what was typed? |
| `fecheck.py`, `pre.py` | our own frame solver: check a saved result, or work out a model before typing it |
