# Making the film again

`WORK` is a private job folder. Build the Amiga drive once with `../../try/setup.sh WORK` (in the box, from the workshop), then
copy `start.sh stop.sh drive.py amiga.fs-uae` from here into `WORK/amiga/` and `film.py parts.py script.tsv` into `WORK/film/`.
`start.sh` names the second drive `Work:`.

    tools/box timeout 60 bash WORK/amiga/start.sh N --uae_fpu_model=68882 --ntsc_mode=1 --uae_cpu_speed=max
    tools/box timeout 2400 python3 WORK/film/film.py N boot project post knob paint save ground

Stop and start again with a new, empty project drawer (keep `trophy.iob` and `turf.iob`), then:

    tools/box timeout 3000 python3 WORK/film/film.py N boot prep stage light sky sub render show

`prep` is not filmed. `Work:` must hold only `trophy.iob` and `turf.iob`: the film picks them by their place in the file list. (The Stage Editor asks for a frame number when an older project is entered again, and that box would not
close under the script, so the second session makes its project afresh.)

Voice: one WAV per line of `script.tsv` in `WORK/voice/` (`shared/voice/speak`). Convert the finished
`Work:prize.imp/proof.pix/pic0001` to `WORK/render.png` with ffmpeg, then `edit.py WORK OUT.mp4`.

Do not use `--uae_cachesize` (JIT): the emulator froze under it.
