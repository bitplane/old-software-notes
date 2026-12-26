# Film scripts

The scripts operate from the work folder with `plan/`, `scripts/`, `shots/`, `work/` and its own Isoptikon Wine setup in `boxes/free/`. Set `ISO_REPO` to the workshop directory if it is not the work folder’s sibling. Set `ISO_SPEAK` to the workshop speech helper. Choose a free hidden display and use the same number in `ISO_DISPLAY` and `ISO_CAPTURE_DISPLAY`.

- `start.sh rehearse` starts a fresh session, runs the cue list, and stops the session.
- `narrate.sh` makes one WAV for each line in `plan/script.txt`.
- `start.sh record` starts a fresh session and captures its 768 by 576 Isoptikon window while `play.py` follows the cue list. `actions.py` contains the menu, pointer and drawing operations.
- `cut.py` assembles the window capture and narration. It trims the save dialog from the film and sets the final level. `check-film.py` reads the final stream, measures loudness and still frames, and makes contact sheets.
- Use fresh sessions to export the EMF and BMP. Set `ISO_OPEN` to the native drawing’s Windows path, and run `start.sh emf` and `start.sh bmp` separately. The direct launch keeps the EMF description clean. For the rechecks use `start.sh reopen` and, without `ISO_OPEN`, `start.sh import-emf` and `start.sh import-bmp`. `verify.py` checks the three delivered files.
