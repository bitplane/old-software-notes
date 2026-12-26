# ST CAD 1.2 by Yaron Kidron: how to work it

A very small drawing program for the Atari ST, from the 1980s, in English. **It isn't ST-CAD 1.63**, a German program for the same computer, whose notes are in `st-cad/`.

- We tried everything here on the real program, except lines marked **[read only]**. Those come from its manual.
- Places are dots of the screen, 0,0 at the top left.
- The guide for users is `docs/st-cad-kidron.md` in oldcad, with every command. This page has what isn't in there. The file layout is in `format.md`.

## 1. Source and terms

- From a disc of Atari programs: https://discmaster.textfiles.com/browse/10760/Atari%20Forever%201/Atari%20Forever%201.iso/serie_xe/xe_157
- `st_cad.prg`: 32423 bytes, sha256 `390aa1b7342e5f2a7bbfe08bad45520e95223a6fc20ba68988d77290ec143434`. `st_cad.doc`, the manual: 7019 bytes, sha256 `9753ade5832709bbc8e9cca94a073223b951e5e383b99615344de56556cf2e9c`. The folder has no drawings with it.
- "This program is Share Ware! It is not public domain, but you are welcome to make copies of it." Money is asked for, but no sum. No key, no limit, no copy protection. We didn't change the program or take it apart.

## 2. The setup we used

- Hatari 2.6.1 as an STE at 8 MHz, with the free EmuTOS 1.4. No Atari ROM. Its drive C: was a folder with only this program in it.
- **1 MB of memory, not 4.** The program draws past the bottom of the screen without checking. With 4 MB that's the end of all memory, and it crashes at once. With 1 MB it does less harm.
- Black and white for nearly everything, once in colour at 640x200. Colour needs no help here, but the program uses none.

`tools/` has the scripts. `fresh` starts the emulator and goes to the empty drawing, `do` runs a few lines of Python with mouse and keys, `bg` and `w` do the same for long jobs, `st.py` has the functions (`cmd`, `two`, `L`, `R`, `opt`, `save`, `load`). `testdata.py` draws the test drawings, `mktries.py` makes the hand-made files, `tryfile.sh` loads each in a fresh start. `st_cad_kidron.py` reads the drawings and `compare.py` checks them against the screen.

## 3. What we learned about working it

- The two boxes at the start want clicks: OK at 316,239, High at 276,236, Medium at 362,236.
- Wait half a second after each command and a quarter after each click. Nothing was lost then.
- **Texts in a row went wrong.** With one TEXT right after another, 4 of 12 landed at the place of the one before, two times over, as if it had taken the last click once more. Waiting or moving the mouse first didn't help. With `TEXT STYLE` 1 before each one, 21 of 21 were right. Points and KLINEs in a row were right without it, 12 of each. We don't know if it's the program or EmuTOS.
- An error box with Abort ends the program, back to the desktop. Commands typed on top of it end up in the desktop.
- The pointer leaves gaps in what is drawn under it. Move it away before taking a picture.
- FREE and ERASE leave traces in mode 3, as they draw in the current mode and line style too.

## 4. Faults worth knowing

They're all in the guide, with the numbers in `format.md`:

- Round shapes come back in the wrong size after REDRAW, UNDO or LOAD. Not an effect of the emulator: it's a wrong subtraction, always the same.
- That can crash it: a circle at 380,80 with a radius of 30 comes back with 350, and loading the drawing ended in a bus error.
- 800 objects are the limit of a file. The manual says 5000 points. SAVE past that ends the program and leaves half a file.
- LOAD with a wrong name ends the program.
- Styles aren't saved. Points aren't shown again.

## 5. Not tried

- Low resolution, which the manual allows. **[read only]**
- Atari's own system. EmuTOS shows text style 7, shadow, as plain letters, and perhaps that's only EmuTOS.
- A screen print with Alt+Help, which would come from the system and not from the program.
- Sending in the money, for the "better versions" that it promises. We found no later one, but didn't search for long.
