# Recording and checking the pot-carrier film

The film follows one drawing run in the Sundtec Software Systems PD CADD 2.1A demo. The opening is a view of the same board with the rim layer restored, filmed after the save and reload. The command close-ups are enlarged from the recorded screen. The 24 mm detail uses PD CADD's own Zoom Window. The coordinate export was recorded between the handhold and the rim guides and cut from the film.

[script.tsv](script.tsv) contains the narration in viewing order. [choreography.py](choreography.py) gives the mouse and keyboard actions for each beat. The original drawing inputs and keyboard-only rehearsal are in [the plan](../plan/steps.md).

From the workshop root, use a fresh writable directory and two free hidden displays assigned to the job.

```sh
workshop=$PWD
work=$HOME/tmp/oc-film-pd-cadd-retake
scripts=$workshop/programs/pd-cadd/new/film/scripts

python3 "$scripts/narrate.py" "$workshop" "$work/voice"
"$scripts/session.sh" "$workshop" "$work" 917 record
python3 "$scripts/cut.py" "$work/take" "$work/voice" "$work/pd-cadd.mp4"
"$scripts/session.sh" "$workshop" "$work" 918 reopen
python3 "$scripts/check-film.py" "$work/pd-cadd.mp4" "$work/take/edit-timing.json" "$work/review"
```

The capture is continuous. During recording, the timed input script drives the program against the durations of the rendered voice lines. The cut moves the opening to the front, joins the remaining footage, and lays back the voice. The MP4 includes English captions and chapters. Use the final cut to check the menu selections, both typed copy offsets, the four fillets, the 24 mm detail and the reloaded drawing.

The recording writes the three native outputs in `take/dosbox/dos/PDC`. The reopen step checks their geometry, opens the DWG and places the BLK in a fresh instance, and reads the DO in the DOS shell. Screenshots from that instance are written to `pictures`. The recording's `08c.png` shows the live 24 mm close-up.
