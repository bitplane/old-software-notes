# Tools for Rad CAD

Copies for reference. `EMU_HOST` stands for the machine the emulator ran on.

- `boot.sh`: runs DOSBox-X on a hidden display. `pc CYCLES` restarts it at another speed
- `p`: runs a few lines of Python that work the program, and fetches the pictures. The files in `draw/` are such lines, one file for each group of drawings, and `s.start()` comes first
- `radlib.py`: the mouse, the keys, and reading the program's letters from the screen. The letter shapes aren't here. `learn` makes them from words on the program's own menus
- `raddump.py`: lists what is in a `.CAD` file
- `film/`: how the film of the hand pump was made. `head.txt` and `1.txt` to `8.txt` are the takes, `go.sh` does them, and `recorder.py` films the hidden screen. 8 is a separate take of the position numbers, 5 the trial before Cleanup, and 7 the finished movement. `timeline.py` holds which moment of which take goes with which sentence, and `cut.py` puts it together. `look.py` and `flash.py` measure how often the picture changes
