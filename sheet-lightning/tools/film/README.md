# Sheet Lightning recording and edit

The [narrated cues](cues.txt) are the final script. Read the narration in the
last column. The fourth column is the mouse and keyboard replay. The
[timeline](timeline.tsv) gives the start and end of every cue in the film.

The film starts with the finished design, then follows its construction.
Close views use the real pixels from the DOS window. The edit shortens
mouse corrections, holds on the completed numeric inputs and closes on
the printable A4 pattern. The unfolded views and export were captured after
reopening and recutting the filmed 136 mm GRD.

## Rebuild in a private folder

The tools need the workshop, DOSBox-X, Xvfb, xdotool, FFmpeg, Python with
Pillow, Pycairo and Matplotlib, and Poppler. Use a fresh take directory and
a free assigned display. The scripts start and close their own hidden DOS
sessions.

```sh
python3 record.py narrate /path/to/take /path/to/oldcad-data
python3 record.py record /path/to/take /path/to/oldcad-data --display :973
python3 print-pattern.py /path/to/take/c/SHEET/SEEDF.HGL /path/to/seedling-can-a4.pdf
python3 cut.py /path/to/take /path/to/seedling-can-a4.pdf /path/to/sheet-lightning.mp4
python3 check-film.py /path/to/sheet-lightning.mp4 /path/to/take/edit/final.tsv /path/to/check
python3 check-drawings.py /path/to/testdata /path/to/oldcad-data
```

To pick up at the unfolding on another display, call `record.py record` with
a fresh working directory and `--resume /path/to/take`. Use `--from-cue` and
`--through-cue` for shorter pickups. Pass each of those directories to
`cut.py` with `--pickup`. The recorded cue times are in each take's
`take.tsv`. Adjust `edits.tsv` and `holds.tsv` against a new recording because
pointer travel and input timing vary. The raw recordings and uncompressed
voice tracks are in the working folder.

The additional export samples came from the revised GRD. In Sheet
Lightning, use **Arrange → Pattern** to place element 1 and element 2. Save
the arrangement as `SEEDSH.GRD` and export the DXF, HP-GL and XY sheet files
from **Output → Files Output**. Run **Compute → Cut_Wire_Model → ALL** before
exporting `SEEDW.DXF`. Use **File → Parametric → Transfer Design**, then
**Save As**, to save the group and parameter list.
