# Scripts for the `testdata/fine` set

Run in the box, from a work folder `~/work/pd-cadd` that holds a copy of `new/setup` and an empty `dos/PDC/SCRIPT`. The scripts go in its `scripts` folder. Display 480. `cycles=fixed 40000` in `tools/dosbox.conf` is quick enough.

1. `python3 -B -I scripts/make_di.py` writes every Data In input. Do this before the start: DOSBox-X doesn't see files added later.
2. `WORKSHOP=... bash scripts/start.sh` starts the hidden display and PD CADD.
3. `python3 -B -I scripts/jobs.py NAME ...` draws and saves the named drawings (the names are the file names). `ED` drops loaded blocks, so the placed-block drawings load `.BLK` files from `dos/PDC/BLK`: make `BSRC BSRCC BSRCT` first, copy their `.BLK` files there and restart. Then `NESTSRC`, copy `NEST.BLK` there, restart.
4. After a restart, `FINE=.../testdata/fine python3 -B -I scripts/reopen.py NAME ... BLKA.BLK ...` opens each again, checks the name in the status box and takes its picture.
5. `bash scripts/stop.sh all`.

Clicks: with the 200 × 150 frame fitted by `ZA`, model (X, Y) is at pointer (63 + 2.567X, (403 − 2.567Y) / 0.85). A right click snaps to the nearest end point.
