# Tools for Rad CAD

Copies for reference. `EMU_HOST` stands for the machine the emulator ran on.

- `boot.sh`: runs DOSBox-X on a hidden display. `pc CYCLES` restarts it at another speed
- `p`: runs a few lines of Python that work the program, and fetches the pictures. The files in `draw/` are such lines, one file for each group of drawings, and `s.start()` comes first
- `radlib.py`: the mouse, the keys, and reading the program's letters from the screen. The letter shapes aren't here. `learn` makes them from words on the program's own menus
- `raddump.py`: lists what is in a `.CAD` file
