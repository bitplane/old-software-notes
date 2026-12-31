# Running GeoCAD 1.0 (Atari ST) here

Everything runs in the box. Scripts in `notes/tools/`; settings `W` (work folder, default `~/work/geocad-atari`) and `N` (display, 127).

    T=$PWD/programs/geocad-atari/new/notes/tools    # from the top of the workshop
    tools/box bash $T/start.sh                 # Xvfb + Hatari: ST, 4 MB, mono 640x400, EmuTOS 1.3, autostarts C:\GEOCAD\GEO.PRG
    tools/box bash $T/d.sh k:Return w:2 s:boot # drive: steps are listed at the top of d.sh; screenshots in W/shots

- First run unpacks `original/CCE_1097.ZIP` into `W/st/GEOCAD` and copies `GEOCAD.INF` (search paths).
- Wait ~22 s after start, then Return closes nothing harmful; the "Nicht registriert?" window stays behind the map windows.
- Stop: `tools/box bash -c 'kill $(cat ~/work/geocad-atari/hatari.pid) $(cat ~/work/geocad-atari/xvfb.pid)'`. Start again the same way (start.sh removes the old fifo).
- **`ff:off` before typing.** With fast forward on, keys repeat (540 became 555...). `ff:on` only while computing.
- Map size for screenshots: Parameter > ..Größe, "fest" 540 x 320 (click the field at 262,217, Escape, type, Tab, Escape, type, OK 343,247), then close the map (Control+U) and open it again: the window is then large.
- A new or loaded map is blank until Control+N. Full world map with all objects: 60-100 s even with fast forward. Keys pressed while computing may be ignored; Control+C aborts.
- Menus open on hover: `m:260,9` (Parameter), then click the item.
- Toolbar of a large window (x=37): y = 88 Typ, 123 scissors, 158 full size, 193 (arc with point), 228 grid, 263 rotation, 298 output, 333 compute.
- `EXTRA="--cpuclock 32"` for start.sh makes computing much faster. Scissors and toolbar icon 4 need a held press (`m:X,Y down up`), not `c:`. Size dialog with a map open asks JA (344,239). Alerts: Alt+A = Abbruch; typed Return takes the default.
- Test maps (`testdata/fine/`): `notes/tools/checkfine.py testdata/fine` compares the reader with what was set. Clicking the Hauptpunkt icon may show "compute first" even after computing; the next press on OK or the sheet still moves the centre.
