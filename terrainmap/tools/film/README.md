# Making the film again

Work folder with `tools/`, `input/`, `voice/`, `pids/`, `shots/`, a Wine prefix with `TMAP.EXE` in `drive_c/tmap`
(no `z:` link). Say each line of `../script.tsv` into `voice/NN.wav` (`shared/voice/speak`, length scale 1.05).

1. In the box: `WORKSHOP=... bash tools/start.sh`, then `python3 tools/take.py` (every step as a still, `scenes.json`).
2. `python3 tools/retake26.py` (the last scene, on the reopened map), `python3 tools/trough.py WORK`.
3. `python3 tools/banners.py WORK`; copy the message without a person's name to `WORK/banner.png`.
4. `python3 tools/edit.py WORK out.mp4`, again with `ONLY=01` and `ONLY=17`, then `python3 tools/finish.py WORK terrainmap.mp4`.

The pointer is drawn in the edit from the logged positions. The program's scrolling advertising line is held on one
message in every picture, because one of its messages names the author.
