# Running FLO for a workshop session

The guide has the Amiga-side installation steps. These notes record the tested emulator launch for the film and later checks.

The working folder `~/tmp/oc-try-floorplan-construction-amiga` holds the prepared `workbench/` boot volume, the clean-start floppy copy `flo-clean.adf`, the unmodified data disk copy `data.adf`, and the `verify/` volume used for reopen checks. The published fixtures are in `new/testdata/`. `verify/` also contains the maker's example and temporary import probes. Use a separate writable drawings drawer for a new session.

The Workbench test used the shared FS-UAE 3.2.35 binary and `KICK31.ROM`, A1200 with a 68020, 2 MiB chip RAM and 8 MiB fast RAM in PAL. Mount a copy of `workbench/` as the first hard drive, label it `System`, and mount a working drawing directory as the second hard drive, label it `Drawings`. The first volume's `S/Startup-Sequence` assigns both FLO volumes and starts the program from `FLO:`. The optional floppy is unnecessary for saving to the mounted drawer.

Use a hidden X display assigned to the session. The FS-UAE options `--mouse-integration=1 --automatic-input-grab=0` let guest coordinates follow the host pointer. Xvfb and FS-UAE worked together when both used the Mesa EGL vendor, with `__EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json`, `__GLX_VENDOR_LIBRARY_NAME=mesa` and `LIBGL_ALWAYS_SOFTWARE=1`. Xvfb with GLX disabled produced a window without a working OpenGL context. The local `launch-verify.sh` shows the command and tracks its own process IDs. If reusing that shell script, make a session copy, set its assigned display and use a fresh base directory and stop marker.

The drawing frame occupied 832 × 520 pixels at (96, 52) with an FS-UAE 900 × 700 window on a 1024 × 768 Xvfb display. The right mouse button holds the pull-downs open. Leave time for the Amiga to repaint between commands, and hold clicks briefly if driving the window with XTest.
