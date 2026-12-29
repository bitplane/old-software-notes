# Running and driving Giga-CAD 1.0 (C64) in the box

VICE 3.9 `x64sc`, inside `tools/box`, the program inside `tools/sandbox` (no network). Display 158 was used.

## Set up a work folder (`$HOME/work/giga-cad` inside the box)
- `roms/`: `kernal-901227-03.bin`, `basic-901226-01.bin`, `chargen-901225-01.bin`, `dos1541-325302-01+901229-05.bin`
  (from the official vice-3.9.tar.gz, `data/`; Debian's package has none).
- `scripts/`: copy of `tools/` here.
- `disks/system.d64`: the one D64 from `original/giga-cad-v1.zip` (disk name `giga cad s2 vord`).
- `disks/work.d64`: a copy of it with room to save, because the original has 0 blocks free:
  `c1541 disks/work.d64 -delete "listing 2" "listing 3" "listing 4" "listing 6" -validate`
  (the four `listing` files are the uncompiled BASIC sources; `petcat -2` turns them into text). The program wants at
  least 25 free blocks on the system disk (64'er errata).

## Start, drive, stop
```
tools/box timeout 90 bash .../scripts/start.sh [DISK.d64]          # boots "loader"; VICE stays running
tools/box timeout 60 python3 .../scripts/g.py warp:on w:45 warp:off s:boot  # loading takes long
tools/box timeout 60 python3 .../scripts/g.py g:48,51 f k:space    # Erstellen (the editor)
tools/box timeout 60 python3 .../scripts/g.py quit                 # Alt+Q: the only safe way to stop after a save
```
If W or D differ: `W=... D=... bash start.sh`. `start.sh` also starts Xvfb and openbox (ids in `xvfb.pid`, `openbox.pid`).

- `inner.sh` + `monproxy.py`: a proxy to VICE's remote monitor that runs inside the sandbox (commands through a FIFO).
  `g.py` uses it to read the cursor sprite (`g:X,Y` moves it exactly), to set the rubber-band end (`p:X,Y`, writes
  the BASIC variables at $4654 = x and $461C = y of `cad.create`), and to write the disk image (`flush`).
- `g.py ready`: in the editor, warps until the icon box has its **double frame**. Keys sent before that are lost.
- `nav.sh edit|exit|save NAME|load NAME|back`: menu walks. `obj.sh NAME 6:20 ...`: draw, transform, save, clear.
- Joystick in port 2: keypad `/ * - +` (up, down, left, right), keypad Enter fires. C64 `←` = host `End`,
  CLR = shift+`Home`, F1 = `F1`.

## Screen coordinates
- Screenshot (720x544): C64 pixel (bx, by) is at screen x = 60 + 1.875·bx, y = 95 + 2·by.
- Cursor sprite position = (bx+21, by+47).
- Menu words, as sprite positions (y = 51): main menu Erstellen 48, Disk 133; editor Fläche 40, Löschen 288, Exit 329.

## Traps
- Never kill VICE after a save: the new file stays unclosed (`*seq`, 0 blocks). Alt+Q, or `g.py flush`.
- The computer is often busy; wait and look after every step. A picture taken while the outline blinks may look empty.
- Do not use `-`, `+` or other punctuation in typed names through `xdotool` (VICE's positional keyboard maps them
  differently).

## Added later
- `boot.sh [DISK]` restarts VICE, waits for the main menu (then `nav.sh edit`).
- Warp is set through the monitor (`warp:on` / `warp:off`). Toggling it with Alt+W left Alt stuck when a script was cut
  off: warp inverted, Returns lost, and a typed `q` quit VICE. If keys behave oddly:
  `xdotool keyup Alt_L Control_L Shift_L`.
- Scripts longer than a few minutes: start them in the box with `setsid timeout 1500 bash x.sh >log 2>&1 &`.
- The "still/ready" waits and fixed waits are tuned for a loaded machine; one object takes a few minutes.

## Fast way (second agent): VICE snapshots and the keyboard buffer
`tools/d.py` = `g.py` plus the commands below (`scripts/d.py` in the work folder). `start.sh` now starts VICE with
`-sound -sounddev dummy`: with `+sound` every snapshot restore opens a "VICE Error" box ("Cannot initialize SID
engine") that swallows the joystick. (The box shows up as a **black rectangle** in window screenshots.)
- `dump:NAME` / `restore:NAME,DISK`: `snap/NAME.vsf`; restore also attaches the disk (default `disks/work.d64`). A
  restore takes a few seconds instead of minutes of loading. Ones made: `main` (empty main menu), `disk` (Disk menu),
  `editor` (empty editor), `fl` (Flaeche, cursor on screen (130,70)), `rot` (Rotation, cursor on (130,100)),
  `turned` (main menu with `ob.cuberot`), `shade` (Modi menu with hidden line and shading on). Restart VICE = new
  snapshots advisable.
- `kb:TEXT` / `ky:TEXT` (ky empties the buffer first): VICE's `keybuf`; nothing gets lost. `\x0d` Return, `\x5f` C64
  left arrow. Good for **menus and prompts**. (In shell `bash -c '...'` write `\\x0d`.)
- **Not for editor commands** (surface placing, Form symbols): the program's machine-code cursor loop waits for a real
  key. Use `key:K` (empties the buffer, holds the host key 0.5 s): `key:4`, `key:asterisk`, `key:End`, `key:0`. A stale
  character left in the buffer is otherwise taken for the command. Then answer the prompt with `kb:60\x0d`.
- Loading: `tools/reopen.sh NAME...` (needs the `disk` snapshot). Rendering: `tools/draw.sh TAG` (not yet run in its final form).
- The surface blinks: a picture taken in the "off" phase shows empty views. Wait, or take two.
- Editor bar words (sprite x, y 51): Flaeche 40/45, Rotation 95, Form 143, Makro 191, Zeichnen 236, Loeschen 291,
  Exit 329. Main menu: Erstellen 48, Form 98, Disk 133, Zoom 167, Darstellen 220, Zusaetze 282, Modi 327.

## Third session
- `tools/f.py` = `d.py` plus `till:word,sec` (warp until a text screen shows word), `bm:sec` (until a bitmap screen),
  `sw` / `t?` (C64 seconds by VICE's stopwatch), `txt` (print the text screen). Use it for all driving.
- `tools/start2.sh`: `start.sh` with `PRG=cad.movie|cad.hardcopy` and `EXTRA=` options (printer:
  `-device4 1 -iecdevice4 -pr4drv raw -pr4output text -pr4txtdev 0 -prtxtdev1 $W/print.raw`).
- `monproxy.py` now closes a broken connection and waits 90 s (on a loaded machine the monitor stopped answering);
  `g.py` `pos` retries a short reply. Run long scripts in the background, `timeout` inside the box.
- A script that attaches a data disk must attach the system disk again before Erstellen.
