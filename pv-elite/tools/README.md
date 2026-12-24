# Tools for working the PV Elite demo

Copies of the scripts that ran the program in DOSBox-X on another machine, `EMU_HOST`, on a hidden display. They expect the folder `~/tmp/pv-elite-learn` on both machines, with the unpacked demo in `c/PVDEMO`.

- `pv.py`: keys, mouse and pictures. It reads text screens with a table of the PC's letters, `font9.b85`, which isn't here.
- `pvlib.py`: the program's buttons, fields and forms by name.
- `pvi.py`: prints a `.PVI` file as texts. Works by itself: `python3 -I pvi.py FILE [all]`.
- `heads.py`, `noz.py`: measure the program's own PCX pictures.
- `samp.py`: prints the maker's samples in short, to compare. Give it their folder.
- `up`, `r`, `k`, `py`, `sh`, `get`, `getf`, `put`: start, run, press, script, look, fetch.
- `jobs/`: the two practice pieces (`tank`, `still`), `hand` for hand speed, and `ref`, `refs` for the pictures of every vessel. Put the text of `hand.py` in front of a practice piece.
