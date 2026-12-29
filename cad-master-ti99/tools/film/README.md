# How the film was made

`make.sh WORKSHOP WORK` records and cuts. `play.sh` runs `film.lua` in MAME (no window, AVI written in emulated time). The take files say,
line by line, which words start, which keys go down and where the camera looks; the pencil and the box marks are steered by reading their
sprites from video memory. `cut.py WORK OUT.mp4` reads the logs, follows the camera, draws the key caps, runs silent stretches at 2 to 3
times the speed and lays the voice (`--plan` prints the timing only).
Work folder: `scripts/` (these files), `emu/` (ROMs, disks: see `../../notes/how-to.md`), `voice/ID.wav` and `voice/len.txt` from `lines.txt`.
`take1b.txt` pieces p02, p02c, p06 and p09 are in the cut under r1, p12 and p14 under r1b, `take2.txt` under r2.
The floor line in 13a did not draw and is left out (`SKIP` in `cut.py`). The words of 06d are added in the cut (`EXTRA`).
`make.sh` gathers the commands that were run one at a time; it has not been run from start to end as one script.
