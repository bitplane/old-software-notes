# MaxonCAD file tool

Run the drawing reader with Python 3. It reads drawings and both symbol library formats, uses the standard library, and
writes JSON to standard output.

```sh
python3 -I notes/tools/read-mcd.py testdata/angle.mcdraw
python3 -I notes/tools/read-mcd.py testdata/angle-v1
python3 -I notes/tools/read-mcd.py testdata/parts.v1lib
```

Geometry from native binary files keeps the units in the file.
Divide coordinate and distance fields by 1000 to obtain millimetres.
Native angle fields are in radians. The older binary format stores angles in turns scaled by 2³⁰. Unmapped native records are listed by
tag, offset and length. The legacy reader reports where it first
encounters an undecoded record. See [format notes](../format.md).

## Reopening a batch in Workbench

The `setup/` drivers automate the same mouse and keyboard actions as
the guide. Copy them into a separate job folder with the Workbench hard
disk named `sys`, its launch watcher, an empty writable `work` volume,
an FS-UAE base directory, the workshop's `hidden-display.sh`, and a
Kickstart 3.1 ROM. Put FS-UAE and `xte` under `bin/`. Place
`fs-uae.dat` under `share/fs-uae/` if the emulator uses that search path.
The hard-disk startup must run its watcher, which executes files passed
to `sys/cmd/go`. The watcher and startup were adapted from the
existing MaxonCAD demo setup. Add the assigns described in the setup notes.

With an unused, assigned hidden display and three example files in
`work/`, the test invocation is

```sh
MAXON_DISPLAY=692 MAXON_FILES='angle.mcdraw angle-v1 angle.dxf' \
  ./work-session.sh reopen-files.in
```

The input driver uses Xvfb, xauth, xdotool, NumPy and Pillow.
The screenshots go in `shots/`. The host launch permits local X11
sockets, disables guest networking, and mounts only the two private
Amiga hard disks. The emulator shuts down when the batch finishes.

## Checking the raster exports

```sh
python3 -I notes/tools/check-raster.py testdata/output/angle.iff testdata/output/angle.tif
```

The script checks the byte stream against the page dimensions and
reports the number of foreground bits. The TIFF check reads the PackBits
stream directly because the writer omits the strip byte count.
