# PageRender3D v1.0 files

Made by Michael Abrams and Mindware International, Barrie, Ontario (from text inside `Page3D`).
Everything below was seen with the program running unless marked otherwise. No file has an extension by rule.

## Facet file ("Work Object"): the drawing format

Plain ASCII, LF line ends. One object per file.

    facet   cart   Results:cube6              <- "facet", coordinate system, name
    center  0.000  0.000  0.000               <- object centre (trailing space as written)
    axis  theta 0.000   phi 0.000             <- rotation axis direction, degrees
                                              <- blank line
    f00   6 -6 6   6 -6 -6   -6 -6 -6   -6 -6 6     <- one facet per line

- **Coordinate system**: `cart` (x y z), `cyl` (rho phi z), `spher` (rad theta phi), `tetra` (first value 10 with
  angles 0 0 / 109.5 0 / 109.5 120 loaded and saved unchanged; meaning from the program's prompt "rad theta phi",
  geometry not checked). The program saved each file back in the system it was loaded in; typing `csys spher`
  did not change it (that setting is for the move buttons, from a text in the program). Angles in degrees;
  theta from +z, phi from +x (the spher and cyl test triangles drew in the same place).
- **Name**: what you typed after `save work as`, volume included. On load the reply uses the file's own name.
- **center**: taken from the file as it stands, not recomputed (`center 1 2 3` was kept). `move` shifts it.
  `center`, `axis` and facet coordinates are all absolute; units are centimetres.
- **axis**: `rotation axis 90 0` writes `axis  theta 90.000   phi 0.000`.
- **Facet line**: 3 hex digits RGB, 4 bits each (`f00` red, `0af` the default blue), then x y z per corner.
  Writer layout: 3 spaces between corners and after the colour, 1 space inside a corner.
- **3 to 6 corners.** 2 or 7, 8, 9, 12 corners: `Error in "NAME"; line N` / `Can't load "Results:NAME"`. 1 corner: the same.
- **Front side**: corners run clockwise seen from the front. A facet seen from behind is not drawn (with
  FrontFacetsOnly on, the default). `testdata/sqred` and `sqrev` differ only in corner order.
- **Numbers**: written with up to 3 decimals, trailing zeros dropped, `-0` occurs. `+8.0`, `.0`, `0e0`,
  `-4.00000` were accepted. Arithmetic is Amiga fast floating point: 90 came back as `89.999`.
  A missing corner or too-large values were not tried.

### What the loader accepts and refuses

| File | Result |
| --- | --- |
| uppercase colour `0AF` | loads |
| no newline at the end | loads |
| header with no facets | loads, `has 0 facets` |
| single spaces in the header (`facet cart x`) | loads |
| tab between values | error at that line |
| commas between values | error at that line |
| one facet split over two lines | error |
| two-digit colour | error |
| CR LF line ends | error on line 2 |
| no `center` line, or no `axis` line | error |
| blank lines before `facet` | error on line 1 |
| a second `facet` header later in the file | error (one object per file) |
| no header at all | `Not Facet, Setup or IFF File` |

The files of the program's own `3DLib` (disk 1) have the same layout with whole numbers or 3 decimals in the header.
Comment lines start `^` in scripts; whether a facet file may hold them was not settled.

## Shapes drawn with the mouse

Create Object (Flat or Cylindrical) builds on the page plane, not at the origin: with the start view the saved
`center` is about 57.705 57.594 57.739 (the middle of the page, not of the shape) and `axis  theta 35.264
phi 225.000`. See `testdata/facet/c_cyl8` and `try/box1`.

## Script file

Plain text. First line `script   NAME`; then one command per line, `;` separates commands, `{ ... }*N` repeats,
`^` starts a comment (from disk 2's scripts; `{ }*6`, `;` and `echo` run here). Run with `read NAME`.
A failing command ends the script; in our runs the only sign was that later `echo` lines never appeared.

## Setup file

Plain text, first line `      setup     filename: NAME`, then a fixed table of labels and values (see
`testdata/setup/setup-default` and `setup-changed`, which differ in DistOPP, AutoDraw, Dither, Genlock, Light,
page width, printer columns, ObservPoint, Icons, Centers and ArraySpacing x). `load` of a setup file restored
it: saving again gave the same text apart from the name line. Colours are 3 hex digits.

## Pictures and animation

- `save iff as NAME`: IFF ILBM of the page only (no console, no buttons), page size and bitplanes as set.
  ffmpeg reads them.
- `anim NAME`, then `save anim` per frame, `anim off`: IFF ANIM (`FORM ANIM` of ILBM frames).
- With Icons on, every saved file gets a Workbench `.info` beside it (not part of the drawing).

## More from the fine test drawings (`../testdata/fine/`, 1 January 2027)

All are text; there are no fixed offsets. `tools/readfacet.py` reads facet, setup and script files.

- Numbers: rounded to 3 decimals (typed 0.0005 was saved `0`, 0.0015 `0.002`); large ones lose precision
  (1234567 saved `1234567.046`, fast floating point). `-0` can turn into `0` when a saved file is loaded and saved again.
- `axis` turns with the object: `rotate x 90` on an upright axis saved `theta 90.000   phi 270.000`; `rotate z` leaves it.
- `mirror` writes the copy with its corners in the opposite order; `stretch x -1` keeps the order (front flips).
- `repro` makes a separate object (the work object); only it is saved unless `merge all` comes first.
- `merge a b` writes b's centre.
- A deleted facet is gone from the file. Moving a point in the Object Editor changes it in every facet that shares it.
- A drawn outline of more than 6 corners is saved as several facets (8 corners: one of 6, one of 4).
- Script written by `record to`: `script   NAME`, empty line, the commands as typed (a `;` line stays one line; a
  menu or button pick is written as a command, e.g. `erase (3)`). Recording to an existing file appends: empty line,
  `^  The following is new entry to script "NAME"`, then the commands.
- Setup table: name/value pairs; `page width` also changes `Dimensions` and `DistOPP`. The saved `BackGround` is
  read back but did not recolour the screen on load.
