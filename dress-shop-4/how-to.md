# Running Dress Shop 4 Lite in the workshop

Dress Shop 4 Lite is not a Windows executable. It is a folder of web pages (HTML and
JavaScript) and a Java applet (`Patterns.class`) that drafts the patterns. It needs
Internet Explorer with Microsoft's Java VM. It runs, unchanged, in **Windows 98 SE under
QEMU**, with the Internet Explorer (5.00.2614.3500) and Java VM that come with Windows. (The
manual asks for IE 5.5; 5.0 has worked for everything tried.) No key or patch was needed to run
it. Wine wasn't tried: its browser engine has no Java applets.

The whole machine is driven through the QEMU monitor (`tools/ds4.py`). There is no display
server and no window, so nothing can appear on the desktop, and the job's display numbers
aren't needed.

## Quick start (the machine is already set up)

Work folder `W` = `~/work/dress-shop-4` (or set `DS4WORK`). `W/vm/ready.qcow2` is
the finished machine: program installed, PostScript printer on `FILE:`, pointer
acceleration off, Welcome window off, 800 x 600 16-bit, one saved measurement set ("Sample
Ten"). `up`, `open`, `down` and `get` were each run once from it and worked.

```sh
cd programs/dress-shop-4/new/notes/tools
W=~/work/dress-shop-4
cp $W/vm/ready.qcow2 $W/vm/disk.qcow2   # only if you want a clean start; loses changes
python3 ds4.py up        # about 3 minutes; run it in the background or with a 300 s timeout
python3 ds4.py open      # about 1.5 minutes: ends on "It's Sew Exciting!"
python3 ds4.py do "click 607 537" "wait 30" "keys ret" "wait 5" "shot meas"   # to Measurements
...
python3 ds4.py down      # closes IE, shuts Windows down, QEMU ends
```

Screens land in `W/shots/NAME.png`; look at them with the Read tool. A shell call is cut
off after 2 minutes by default: give long ones a longer timeout or run them in the
background.

- **The machine is slow** (software emulation). Wait 30 to 45 s after anything that loads a
  page, 10 s after a button, and check the screenshot before the next click. A long `wait`
  is cheaper than a lost click.
- Stop only your own machine: `ds4.py down`, or `ds4.py stop` (by its own monitor socket).
  `ds4.py down` and `get` must be able to finish; never leave it running at the end.
- **Don't use Restart inside Windows**: a warm reboot hangs at the Windows 98 splash. Shut
  down and `up` again.
- **Don't use KVM** (`accel=kvm`): with this disk Explorer crashed ("SHELL32.DLL ... linked
  to missing export SHLWAPI.DLL", "illegal operation"). With `accel=tcg` it is stable.
- The guest clock starts at 1 March 2002, 12:00 at every boot.

## Screen positions (800 x 600, program window open)

The program runs in two IE windows: the title page `C:\DS4\DS4Lite.htm` (maximise it, then
"Click here to continue." at 258,477) and the popup it opens, which holds everything else.
Desktop icon "Dress Shop 4 Lite": 37,470.

| Where | Buttons |
|---|---|
| Bottom of every program page | back hand 362,545; left icon 425,543; page help `?` 490,545; right icon 548,545; next hand 607,540; PRINT link (where there is one) 757,563. The two icons differ by page (Measurements, Garments, Print patterns) |
| Top right | Help Central `?` 737,75 |
| Measurements | standards list 610,72; `\|<<` 330,95; `<` 359,95; `>` 543,95; `>>\|` 570,95; Metric 320,120; Clear 385,120; New 453,120; Copy 521,120; Save 585,120; Name box 380,261; scroll the number list with the arrows at 787,505 (down) and 787,175 (up) |
| Select garments | Skirt 380,69; Pants 380,95; Dress 380,121; Blouse 636,69; Outerwear 636,95; Options 486,119; Accessories 588,119 |
| Fabrics | Colors 234,36; Samples 234,60; Swatches 234,84; Internet 233,108; `<<` 384,59; `>>` 561,59 |
| Print Pattern Pieces | Sloper 297,74; Grid 366,74; Ease 427,74; Right 484,74; Left 544,74; Summary 632,74; Screen 297,101; Quarter 366,101; Full 425,101; Other 483,101; Next Piece 573,101 |
| Quarter/Full view, left panel | Height box 115,123; Width box 115,146; Show 95,169; Black & White 95,199; Adjust Scale 95,274; Edit Curve 95,322; Print It 95,546 |

Lists: click the arrow, then type the first letter and `keys ret`, or click the entry.
Text fields: click, `keys end shift-home`, then `type`.

The first visit to Measurements in a session shows "NOTE: Your measurements will be saved
in a cookie file in your Window's Cookie directory..." (`keys ret`).

## Saving, and getting files out

- **Save** on the Measurements page writes the measurement sets to an IE cookie,
  `C:\WINDOWS\Cookies\anyuser@C__DS4_[N].txt` (`anyuser` because the Windows logon is
  skipped; N changes). Shut down, then:
  `python3 ds4.py get "WINDOWS/Cookies/anyuser@C__DS4_[2].txt"` (quote it; if the name
  differs, list with `7z l` on a raw copy made by `qemu-img convert -O raw`).
- **Printing** to the PostScript printer: press the page's PRINT, OK in the Print box; then
  "Print To File" appears as a taskbar button (click 556,587), type `C:\name.ps`, `keys ret`.
  Then `ds4.py get name.ps` after shutdown. Picture: `gs -q -dSAFER -dBATCH -dNOPAUSE
  -sDEVICE=png16m -r75 -o out.png in.ps`. Ghostscript here can't read from `/data`
  (permission denied): render in the work folder and copy.
- Pattern printing ("Print It") is refused without an authorization code; see
  `explored.md`. Don't try to get round it.

**Reading the cookie while the machine runs** (no shutdown): close nothing, but stop and
continue the machine so QEMU flushes its disk (`ds4.py do "mon stop" "wait 1" "mon cont"`),
then `qemu-img convert -U -O raw vm/disk.qcow2 live.raw` and
`7z e -y -oDIR live.raw WINDOWS/Cookies/`. `W/scripts/grab.sh OUT` does this.
`W/scripts/wait.py NAME` closes and reopens the program, waiting on the screen, not the clock
(`NAME` for two pictures of the Measurements page).

- The title window can take 1 to 2 minutes to appear. A click sent before a page is ready can
  make the pointer drift and land somewhere else: check the screenshot.
- Windows' shutdown hung once (dimmed screen); `ds4.py stop` then.

## Giving files to Windows

Files in `W/xfer/` appear as drive **D:** (read-only, taken at boot). It holds `DS4Lite.exe`,
`DS4Demo.exe`, `mouse.reg` and `win98\` (the Windows 98 SE cabinet files, needed when
Windows asks for its CD: answer `D:\WIN98`).

## The demo

`DS4Demo.exe` (the same file as `DressShop4Demo.exe`) is a self-running screen recording of
a later, fuller build (dated July 2002: Activewear, Waisted Dress, Extras), with player
buttons along the bottom (start, back, play, pause, forward, close, info; 330 to 468 across
at y 582). Run it with `ds4.py do "run D:\DS4Demo.exe"`. It played through Enter
Measurements and reached Select Garments, then stayed there for more than 8 minutes; play
and forward did nothing. The file holds sound (`WAVEfmt`) and this machine has no sound
card, which is the likely cause. An ES1370 card (`-audiodev ... -device ES1370`) was tried
once on a scratch disk, but Windows found no driver for it by itself; we went no further.

## Setting the machine up from nothing

1. Disk: copy `~/tmp/win9x/98/base.qcow2` (another session's Windows 98 SE, 640 x 480,
   made from archive.org item `win98vb`) to `W/vm/disk.qcow2`. Copy the cabinet folder
   `~/tmp/win9x/disk98/win98` to `W/xfer/win98`, the two setup programs from `original/` to
   `W/xfer/`, and `tools/mouse.reg` to `W/xfer/`.
2. `ds4.py start`. At the logon box press Esc. Windows finds new hardware (the disk came
   from another emulator): press Return through every wizard, then restart when asked
   (stop and start QEMU instead if it hangs). The video card is a Cirrus 5446, whose driver
   Windows has.
3. Display settings (`control desk.cpl,,3`): High Color, 800 by 600.
4. `regedit /s D:\mouse.reg` turns pointer acceleration off (`ds4.py` depends on it). It
   takes effect after the next boot. Untick "Show this screen" in the Welcome window.
5. Run `D:\DS4Lite.exe`: OK, then Unzip to `c:/` (the default). It puts the program in
   `C:\DS4` and an icon "Dress Shop 4 Lite" on the desktop. 1628 files.
6. Printer: `rundll32 shell32.dll,SHHelpShortcuts_RunDLL AddPrinter`, Local, Apple, "Apple
   Color LaserWriter 12/600", port `FILE:`, no test page.

## Reading the program without running it

`DS4Lite.exe` is a WinZip self-extractor: `unzip` it into an empty folder. Unpacked copy
and texts in the work folder:

| In `W/` | What |
|---|---|
| `unpack/lite/DS4/` | the program: `*.htm` (all logic is JavaScript in these), `Help/`, `Instructions/`, `Garments/`, `Fabrics/`, `images/`, `Patterns.class` |
| `unpack/lite/DS4/Instructions/DS4.pdf` | the maker's manual, 113 pages (Dress Shop 4.0, 2000) |
| `text/DS4-manual.txt` | its text (`pdftotext -layout`) |
| `text/help/` | the 21 page-help files as text |
| `text/instructions/` | Help Central and the four glossaries as text |
| `text/pages/` | every program page as text, with its controls in brackets |
| `text/alerts.txt` | every message the pages can show |

The text files are made with `tools/htmltext.py SRC OUT` (run with `python3 -I`).
`tools/pages.py FOLDER` lists every page with its controls and links.
