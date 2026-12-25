# Tools for CADRE

We made these while learning the program. They expect a folder `cadre-learn`, and Wine on another machine. `EMU_HOST` is the name of that machine.

| Script | What it does |
|---|---|
| `up`, `sand`, `start`, `mine`, `nap`, `wake`, `stop`, `hidden-display.sh`, `passwd` | the hidden display and the box that Wine runs in |
| `sand-wine11`, `bigstack.py` | the first try, with Wine 11. `sand` now uses a 32-bit Wine 9.0, unpacked in the work folder, which didn't crash. `bigstack.py` copies Wine's 16-bit helper with a larger stack. CADRE itself isn't changed. It crashed less, but not never |
| `calm`, `crashed` | wait for a quiet machine, see whether Wine has given up |
| `m`, `settle`, `shot`, `wins` | mouse and keys, waiting, pictures |
| `g`, `g2`, `g3`, `sheet` | do words of `m` and bring pictures back |
| `reopen` | open a model, saying No to every question about saving |
| `fanpics` | open the film's models again and take their pictures |
| `play.py`, `cut.py` | play and record the film's steps at hand speed, and put the film together. They work in a folder `cadre-film` |
| `openm`, `tour`, `again` | open models again and take pictures. `again` does it without file windows |
| `typein.py`, `T`, `batch` | type a model from a JSON file into the forms, solve and save it. `HAND=1` types at the speed of a person |
| `make.py`, `make-ideas.py` | write those JSON files |
| `spec.py` | is the saved file what was typed? |
| `fecheck.py`, `pre.py` | our own frame solver: check a saved result, or work out a model before typing it |
