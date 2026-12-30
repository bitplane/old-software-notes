From the workshop folder, with WORK a job folder of your own:
1. `bash speak.sh WORK ../plan/script.txt` makes the narration.
2. `bash chain.sh WORK DISPLAY` records: `take.py` parts a (outline, turning), b (stand up, scale, paint), c (views, ray
   trace), d (saving), e (animation), f (reopening after a restart). Every picture is a still with the pointer's place logged.
3. `nice -n 10 python3 -I edit.py WORK OUT.mp4` puts them on a 30-a-second timeline, draws and moves the pointer, zooms and adds the voice.

`proj.py` finds the bowl's floor triangles on the screen from `upright.facet`, a copy saved after part b's `stretch`.
The film in this folder used parts a and b from one run, and c and d from a later one that started from the saved urn
(`take.py DISPLAY p`, then c, d, e); only the view from above differed.
