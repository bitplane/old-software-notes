# Running the 1992 shareware build

Tested with Wine 11.0 in a fresh WoW64 prefix, with Wine reporting Windows 95. The program is a 16-bit Windows NE executable. The archive contains the unpacked files, so copy them into a working directory together, then run `wine SUNSET.EXE` from that directory. The archive's batch installer expects self-extracting files that are absent from this archive.

Use a dedicated hidden Xvfb display with TCP listening off. The test display was :720 at 1024×768, with GLX disabled and Openbox running. The test sandbox mounted the Wine installation, system libraries, a private work folder and the hidden X socket. It had a private home, no network, no Z: drive and no outward user-folder links from the prefix. Use `WINEARCH=wow64` and `wine wineboot -i` to initialise it. Run `wine winecfg -v win95` before launching the editor. Mount only a small system font directory and point Fontconfig at it with a separate cache. The working font directory was Liberation.


The [launcher](../tools/run-wine) accepts a work folder, display number and Wine command. Prepare `box/home` and `box/tmp` in the work folder. Create `box/fonts.conf` as follows.

```xml
<?xml version="1.0"?>
<!DOCTYPE fontconfig SYSTEM "urn:fontconfig:fonts.dtd">
<fontconfig>
  <dir>/usr/share/fonts/truetype/liberation</dir>
  <cachedir>/work/font-cache</cachedir>
</fontconfig>
```

Once the hidden display is ready, run `run-wine WORK DISPLAY wine wineboot -i`. From the work folder, unlink the literal `box/pfx/dosdevices/z:` link. Copy the editor and its companion files to `box/pfx/drive_c/SUNSET`. Run `run-wine WORK DISPLAY wine winecfg -v win95`, then launch it with the command below.

```sh
run-wine WORK DISPLAY bash -c 'cd /work/pfx/drive_c/SUNSET && exec wine SUNSET.EXE'
```

With the normal full font collection the test starts exited during initialisation. Under Windows 95 compatibility with Liberation fonts the editor reached its drawing commands. The splash can remain in the main pane until you make or open a drawing. **Window → Cascade** reveals drawing windows that start invisible. **View → Zoom Page** gives an initial paper view. Click the menus if a shortcut is missed.

Exit through **File → Exit**, then dismiss the shareware reminder. Start a new editor process to verify a saved drawing. Wine occasionally opened its debugger with floating-point exceptions during editing. Closing the debugger sometimes returned to the editor. Save early and check that the file exists and reopens. A blank drawing also gave a write error independently of the debugger.

Native 32-bit Wine 10.0 also reached the splash screen. It exited on a floating-point exception before a drawing could be saved. The successful tests used Wine 11.0 WoW64.
