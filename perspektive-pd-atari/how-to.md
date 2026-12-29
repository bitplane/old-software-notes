# Running Perspektive 1.1

Hatari 2.6.1, mono ST, 4 MB, EmuTOS 1.4 US (from `programs/st-cad-kidron/setup/emutos`), `C:` = a folder with a copy of `original/HIDDEN`, started with `--auto C:\HIDDEN.PRG`.
Scripts in `notes/tools` (settings: `WORK`, default `~/tmp/oc-learn-perspektive-pd-atari`; display :146):

    tools/box bash .../notes/tools/start.sh        # "desk" as argument boots the desktop instead
    tools/box bash .../notes/tools/d.sh home k:Control_L+l w:2 c:300,119 t:HOUSE.PER k:Return w:3 s:shot
    tools/box bash .../notes/tools/stop.sh all

- Run `d.sh home` once after every start: it tells the driver where the Atari pointer is.
- An open drop-down menu swallows keys. Click on empty drawing area first (c:300,250).
- File box: click the Selection line (c:300,119), type NAME.EXT, Return.
- Keys that need Shift are typed with `t:` (`t:'>'`), not `k:greater`.
- Menu positions: title row y=8: Datei 60, Parameter 150, Sicht 223, Edit 272, Flags 322, Support 385, Infos 450. Items about 16 px apart from y≈28.
- A bad PER file hangs the program: stop.sh, start.sh again.
- `read.py FILE...` reads PER, CAD and AOB.
