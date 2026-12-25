# Varkon: raw notes

Version 1.15B for Linux by Microform AB, Örebro, 1997. The window calls itself 1.15A. Its README is from 19 May 1997, and the program files from 3 November. Run on a hidden display of 1280 x 960. Everything here was seen in the program unless it's marked *(read)* or *(not tried)*.

The clean guide is `docs/varkon.md` in oldcad. The files are in `format.md`.

## Terms and limits

- The README says "a restricted version" and "for evaluation only", free to use or copy for that.
- **We never saw a restriction.** Saving, DXF both ways, plot files, surfaces, shading, parts and the editor all work. We didn't look into the program for it.
- It has an error text for a test period that's over. It never came up, on the real date in December 2026. If it does, stop there.
- The date and time go into every file.

## Running it

It's a 32-bit program for libc5. We gave it these from Debian 2.0, unpacked in a folder of our own: `libc5_5.4.46-3`, `ldso_1.9.10-1`, `xlib6_3.3.2.3a-11`. `tools/box` puts it in a sandbox without network and without the home folder. `tools/uname5.c` is a small library that makes `uname` say "Linux 2.0.33 #1", because Varkon writes that into each file.

- **Use a screen with 256 colours** (`tools/up8`). With 24 bits Shade does nothing, without a message. Hide works on both.
- Start: `xvarkon PROJECT JOB -GEOMETRY -LOCAL -i/path/to/ini/linux`. `-DRAWING` for a flat job, `-r` for drafting mode. The two words are only needed for a new job.
- The environment needs `VARKON_ROOT`, `VARKON_PRD` (where the projects are), `VARKON_MDF`, `VARKON_ERM`, `VARKON_LIB`, `VARKON_FNT`, `VARKON_TMP` and more. They're all in `tools/varkon.sh`.
- `mbsc FILE` compiles a program from the command line. To see such a job, put the `.MBO` into `job/`. The start then asks whether to run it, since there's no result yet. Answer y.
- Bash says that `/etc/ld.so.cache` is corrupt. That's harmless.

## Keys and mouse

- Menus are a column of buttons in a small window, one level at a time. Tab goes to the main menu. **It doesn't while a command is asking for a shape or a position.** Right click first.
- After each shape the command starts again. Right click ends it.
- An Input box comes up at another place each time. Its fields can take formulas and parameter names. Text needs quotes.
- **A frame has to be dragged**, with the button held, for a new window. Two clicks do nothing.
- Windows that Varkon opens can land behind the others, such as the one for perspective over a second window. Its switch says "Av" and "På", Swedish for off and on, even in the English version.
- While a Listing window is open, the buttons under it don't answer.
- The View window needs a moment before it takes a click.

## Parameters

Variation, active module, parameters, create: name, prompt, type, value. Edit: name, then the new value, and the box shows the present one. Run draws it again. From the main menu to the new picture it's about 15 seconds.

After Run the view stays, so a wider drawing goes off the edge. Press Auto.

## What makes a drawing follow

- Formulas in the boxes: `w`, `w+15`.
- Positions by "end", "on", "centre" and "intersect". They're written as `startp(#1)`, `on(#1,0.5)` and so on.
- A cursor position is a plain number and stays put. The text of a dimension does too.

## Loops

- `#5` in a loop is `#5.1`, the first pass. The number after the dot can only be a constant: five other ways of writing it didn't compile. We fell into this with a shelf unit. All shelves landed on the lowest one.
- So a part gets its place as a vector parameter, and adds it to every point. See `drawings/lib_board.MBS`.
- A part with `LOCAL` must be given a coordinate system. Without one the run stops with "Csys missing when calling LOCAL module".

## The language, in short

- A flat job is a `DRAWING MODULE`, one in space a `GEOMETRY MODULE`. A geometry module can't have `text`.
- `not` needs brackets around what follows, and works at the beginning of a condition. `a and not b` doesn't compile.
- A constant string has no length: `CONSTANT STRING who="Gate";`
- A label can stand alone as `skip: ;`.
- An empty module doesn't compile from the command line. An empty job made from the menus is fine.
- Comments start with `!` and are lost once Varkon has compiled the text.

## Errors when running

The run stops at the first shape that can't be made. What came before stays. The Listing names the shape, for example `Error in geometrical procedure, ID = #4 - (IN 225 2)` and `Offset too large in segment 2`. The message "New result file created" appears even then.

- `sur_conic` wants a curve as its spine, not a line.
- An offset larger than the smallest bend fails.
- `sur_approx` with `NURB_SUR` made no surface.

## Deleting

A shape that others use can't be deleted: "Entity is referenced ! Blank instead ? (y/n)". Delete the dimension first, then the arc.

## Hide, Shade and perspective

- Hide leaves out what's behind flat faces and surfaces. Lines alone hide nothing.
- Shade gives each face one colour from its pen, lit from the front. Pen 1 is black, so **give everything a pen, or the picture is a black blob.**
- In perspective circles stay where they'd be without it. So don't use it with round shapes.
- The distance isn't kept in the job for a second window.

## Leaving

- "Save all" writes the three files.
- "Don't save" removes `.RES`. `.MBO` and `.JOB` stay as they were.
- Killing Varkon leaves `.RES` empty, and once left `.MBO` empty too. Always leave by the menu.
- A second window opens further right each time the job is opened.

## DXF and plots

- 2D export: create, part, dxf, export. Lines, circles, arcs and text stay. Dimensions and hatches become strokes. Answer n to the question about the corner and type 0.0 and 0.0, and the drawing keeps its own zero.
- 3D export: only `b_plane`. It wrote 6 faces of `block` and dropped its tube and its line without a word.
- Import asks for name, position, size and rotation, and shows a log. The program then has `part(#1,dxf_2D("dims",vec(0,0),1,0));` and needs the file on each run.
- A plot file is a GKS metafile, with an area, a position and a name. It can come back as a part too. Its year is 19126.

## Drafting mode

`-r` changes the title to VARKON-3D/R and the menu to DRAFTING. No variation and no mbs in it, but drag, move, mirror, rotate and copy under edit *(not tried)*. It writes `.RIT` instead of `.RES` and `.MBO`. If a normal job of the same name exists, both live side by side and share the `.JOB`.

## Practice pieces

**A seed tray, 240 wide, from the menus.** Parameter, four lines, a dimension, changed to 330, then a loop for drain holes in the editor, then 210. It worked. What went wrong: the "end" of a line has to be clicked nearer to that end, and the first view shows only what's right of and above zero, so Auto is needed.

**A shelf unit in space, 1200 high.** Written as a program with a part for a board. Three tries: the loop trap, the missing coordinate system, then right. After that, changing the room for a jar from 210 to 300 turned five openings into three.
