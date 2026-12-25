# Tools for Easy Draft

Copies for reference. `EMU_HOST` stands for the machine the emulator ran on, and `USER` for the account.

- `boot.sh`: runs DOSBox-X on a hidden display, with `ed.conf`. `pc CYCLES 'cd FOLDER'` restarts it
- `p`: runs a few lines of Python that work the program, and fetches the pictures as one sheet, made by `sheet.py`. The files in `draw/` are such lines
- `edlib.py`: the mouse, the keys, and reading the program's letters from the screen. The letter shapes aren't here. `learn` makes them from words on the program's own menus
- `dump.py`: lists what is in a `DW` file, with true positions. After an object, they're only relative
- `render.py`: draws a `DW` file from its contents alone, or compares it with a picture of the program's screen
- `gets.sh`: fetches the saved files

In `draw/`: `d1` to `d5` made the test drawings, `d6` the practice deck, `d8` the practice floor, and `f1` opened everything again.
- `where.py`: lists every line of a `DW` file from its start to its end in dots, with objects at their places

In `film/`: how the film of the stage was made. `fhead.txt` and `f1.txt` to `f7.txt` are the takes, and `recorder.py` films the hidden screen. `timeline.py` holds which moment of which take goes with which sentence, `cut.py` puts it together, and `flash.py` measures how often the picture changes.
