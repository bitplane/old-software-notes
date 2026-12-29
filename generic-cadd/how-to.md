# Running Generic CADD 6.0

The workshop copy is the Autodesk DOS Limited Demo Version on a 1.2 MB floppy image. The tested setup already has it installed in `C:\GC`. At the DOS prompt, change to that directory and run `CADD`. The existing configuration uses VGA at 640 × 480. The editor opens the welcome drawing from `DEMO.GCD`. Its other shipped drawings are in the same directory.

For a repeatable workshop run, use a copy of the tested setup. Give DOSBox-X only that copy's DOS drive, boot to `C:\GC`, and enter `CADD`. Keep network access off and run on a free hidden display as required by the workshop. The private work folder has the scripts used in this session. They include the display bootstrap, host restrictions, and a screenshot and input driver.

Use the lower-left prompt to tell a command from its arguments. A two-character command starts when its second character is typed. Enter completes a typed name, number or coordinate pair. Esc cancels a prompt. A few commands launch a separate screen. In Help, F10 returns to CADD.

Run the read-only format inspector locally. [Format notes](format.md)

The launcher in these notes uses the workshop's hidden-display helper and a private copy of the tested DOS drive. It requires Xvfb, DOSBox-X, libseccomp and a `setpriv` with Landlock support. The file rules cover only that copy and the system paths needed to start the emulator. The socket rule allows local X11 and denies Internet sockets. Start it with an assigned display number and stop it from its own terminal.

```sh
tools/run-hidden.sh WORKSHOP_ROOT WORK_DIR DISPLAY_NUMBER
```

The read-only HP-GL preview helper understands the particular absolute pen commands used by this driver. It needs Pillow. It is useful for viewing a plot independently of the demo.

```sh
python3 -I tools/show_hpgl.py PLATE.DPF plate.png
```

Autodesk's product range has moved on from the DOS Generic CADD line. The archive disk is the maker's Limited Demo Version. [Autodesk’s current CAD range](https://www.autodesk.com/solutions/cad-software), [Generic CADD sales history](https://www.cadnauseam.com/autodesk-graveyard/)

## Retail check

The workshop also holds the five 720 KB retail floppies at [generic-cadd-60](../../../generic-cadd-60/info.json). The [retail installation steps](../guide.md#retail-60) show the conventional installer and the tested recovery using its `INSTALL.DAT` file list. English VGA ran in a private DOSBox-X drive with the default IBM VGA driver and a three-button mouse. The editor needed its full font path for dimensions and attributes. `F10` is the native DOS key to finish the list in Attribute Create. In this emulator session the host key did not reach that prompt, and delivering the standard BIOS F10 key in the guest completed it.

The original fixtures were saved in retail, and the GCD header labels the writer 6.0.1. The Limited Demo loaded the retail ellipse, hatch and component fixtures and still refused `DS`. The full edition loaded its own Level 3 DWG and DXF from disk. The [fixture catalogue](../testdata/README.md) links the reopened pictures and records the driver-specific output.

## Mouse in DOSBox-X

With `[sdl] autolock=false` the crosshair sits well away from the pointer and the menu is out of reach. With `autolock=true`, click once in the window and the mouse moves the crosshair pixel for pixel. The middle button runs the highlighted menu entry, whatever the crosshair's position across the screen. At a Y/N prompt the left button is yes and the middle is no. F10, which closes Help and ends Attribute Create, did not get through from `xdotool`.
