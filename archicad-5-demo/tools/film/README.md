# Recording and cutting

Work folder `~/work/archicad-5-demo` with `scripts/` (copies of these files), `voice/`, `take/`, `edit/`, and `wine2/`
(an installed Wine prefix, see ../../notes/how-to.md). Display :367, 1280x720.

In the box:

    bash scripts/prep.sh                          # start the program, ready for the first beat
    python3 -I scripts/film.py ground done D      # play the script and record take/D.mkv and D.json

On the host or in the box:

    python3 -I scripts/voice.py                   # narration lines, before recording
    python3 -I scripts/edit.py take/D film.mp4    # zooms, narration, loudness (needs final.json: which second shows the finished picture)

The sandbox runs Wine from a copy of the prefix in its /tmp: under Wine the free space of C: is only the last 32 bits of
the real figure, and the program refuses 3D work whenever that happens to be under 16 MB.
