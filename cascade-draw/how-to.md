# Running Cascade DRAW

The tested program shows a 1990 copyright. No numeric release number appeared in the screens checked. The private [setup](../setup/README.md) has the keyboard and VGA installation and a blank work floppy. The original archive checksum is in [format.md](format.md).

## First use

With no configuration file, CASSTART opens the hardware screen directly. The default is CGA and Microsoft-compatible mouse. Choose VGA PS/2 8 Color and Keyboard. Use Space to cycle values and Up or Down to move between fields. Enter on Configure System writes BOOTBLOC and rewrites DRAW.BAT. Start a new DOS session so that the selected drivers are loaded once. On later starts, Change Hardware Configuration is below Logon. Blank Enter at Logon opens the drawing list. The documentation says a typed logon name would be stored with the drawing.

The opening menu shows the files on A:. A mounted FAT12 image worked. The earlier screening reported that the list was empty on a host-directory mount. The image can be inspected with [fat12.py](tools/fat12.py). The tool copies the DWG bytes out unchanged.

## Keyboard

On the opening menu, use 11 to create or 10 to edit by name. Enter followed by Ctrl+J worked for a name. Ctrl+J supplied the line feed required after Return on that screen. Menu options run after the second digit. In the worksheet, Enter ends an ordinary number, text line or slash setting. Type a closing parenthesis to finish a coordinate. Esc flips between menu and graphics. The menu keeps the prompt visible, so it helps when entering a run of exact points.

The manual lists numeric-keypad cursor movement and selection, plus a serial mouse and tablet. The tested setup used the keyboard driver. A host mouse click did not act as a drawing pick in that setup. See [features.md](features.md) for which menu operations were exercised.

## File hygiene

Use a blank logon and the clean launch script. A first save with the ordinary setup contained unused RAMBUFF code in the object blocks. Packing the drawing did not clear those bytes. Clearing the resident drawing buffer before CASSTART starts removed them. The clean launcher also sets a fixed DOS date of 1 January 1990. Make each fixture from a fresh start to avoid carrying the previous drawing's name and coordinates through application buffers.
