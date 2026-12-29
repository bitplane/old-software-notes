# Running and driving LandScape V1.0

Tested with the bundled Fred Fish copy, FS-UAE 3.2.35, the shared Kickstart 3.1 ROM and an emulated A1200 with 8 MiB of fast RAM. The application opens a custom screen titled `LandScape V1.0 by Steve Goddard`. The distribution includes `LandScape.docs`, `LandScape.release_notes` and `arp.library`. The supplied library belongs in the Amiga's `LIBS:` directory. The workshop boot script runs the executable from `SYS:LandScape`.

## Start

The initialized copy is in `~/work/landscape-amiga`. Its `system/` and `output/` folders mount as `System:` and `Drawings:`. [prepare.sh](tools/prepare.sh) can recreate the minimal System volume in a fresh working folder using the shared Workbench files and the original application. Copy the three scripts in [tools](tools/) to the working folder if needed.

```sh
cd ~/work/landscape-amiga
./start.sh 1581
```

Keep the start command running in its terminal or command session. It owns both the emulator and Xvfb and stops them when interrupted. Only job displays 1580–1589 are accepted. Mesa software GL is forced because the NVIDIA EGL backend crashed Xvfb on this machine. The FS-UAE software-renderer message fades out after startup. CLI launch, rather than booting a full Workbench, avoids unrelated desktop setup. The Amiga's blank Workbench screen is what remains when the application quits.

For a screen-depth trial with both screens open, copy `system/` to a private volume, copy `shared/amiga/emu-master/lite/C/LoadWB` into that volume's `C/`, and insert `C:LoadWB` immediately after `C:SetPatch QUIET` in its `S/Startup-Sequence`. Point a private copy of `start.sh` at that volume with `--hard-drive-0`. This boot was tested on `:1584`. The LandScape depth gadget sends its screen behind Workbench, and the corresponding Workbench gadget brings LandScape forward again.

In another command terminal, wait until the LandScape title is visible in a capture. Focus the emulator and click once to establish guest mouse capture.

```sh
cd ~/work/landscape-amiga
DISPLAY=:1581 xdotool search --class fs-uae windowfocus mousemove 640 512 click 1
./drive.py 1581 shot:screen.png
```

## Drive

[drive.py](tools/drive.py) uses screenshot-relative coordinates on a 960 × 768 capture of the FS-UAE window. It anchors the relative mouse at the guest's upper-left corner before moving to each position. `menu` holds the right mouse button while traversing the given coordinates and releases it at the last one. Quote arguments containing `>` so the shell passes them unchanged. `hover` takes the same path but leaves the right button down for evidence. Release it with `up:3`. For a menu without choosing an item, pass only its heading coordinates and then explicitly release the button. The tested shortcuts use `Super_R` as the Amiga's right logo key.

```sh
./drive.py 1581 menu:163,42 shot:edit.png up:3
./drive.py 1581 'menu:70,42>70,156>193,156>193,183' shot:save.png
./drive.py 1581 click:228,347 text:Drawings: key:Return text:boundary-lawn.dat click:133,423
```

If a requester already contains a filename, clear that field before typing a new one. Positioning at the right end of the field and using Backspace is available through `click:X,Y` and `key:BackSpace`. `reset` sends Ctrl + both Amiga keys and waits five seconds for the guest to boot the application again. Save first. The start-stage persistence check used a full FS-UAE stop and restart.

All user-created guest output goes into the host `output/` directory. FS-UAE may write adjacent `.uaem` files as host metadata. Preserve the basename without `.uaem` as the program-created output. Wait for a save to finish and check the host file size before copying it. The emulator may briefly expose the new name with length zero. For IFF, the big-endian FORM size at offset 4 must equal the host file size minus eight before it can be reopened. A save in progress can expose partial data with a placeholder FORM size.

## Verified startup and restart

1. In a blank plan press right Amiga+B or choose **Edit → Boundary**. In **Screen Resolution is** the default dimensions were 640 cm across and 246 cm down. Click **OK**.
2. Using screenshot coordinates, click (176,170), (732,170), (732,582), (176,582), and close at (176,170). **Edit → Lawn** uses the same procedure. The seed lawn corners were (300,265), (576,265), (576,432), (300,432), and (300,265) to close.
3. Use **Project → Save → Data**, put `Drawings:` in **Drawer** and press Return, enter `boundary-lawn.dat` in **File**, and click **OK**. A 110-byte native file appeared on the host. Its SHA-256 is `213caaa7adf7f8bc79b127db34fb215a1643f0981c96ff35c542b44e0629f78c`.
4. Stop and start the emulator. The application opens with a blank canvas. Open the Data file with right Amiga+O (or **Project → Open**) and the same drawer and filename. The white boundary and the green lawn reappeared. ImageMagick pixel comparison reported zero differing pixels between the before and after captures. [Before](screen/before-restart.png) · [After](../testdata/screen/boundary-lawn-reopened.png)
