# Running the 2.04 evaluation

## Source and edition

The unchanged repository download is `original/VCadd.exe`, SHA-256 `a22e6d84ab9b750ace99ebf2ed0a524412900b7cbcf24b8a0105c0e03d10a954`. It is a WinZip self-extractor on the July 1998 Czech graphics cover disc. The wrapped application targets Windows 95/NT, and the evaluation screen gives a 30-day period. The program's About box identifies 2.0.4 and credits Numera Software Corporation, 1994–1996. IMSI branded and sold the 1998 evaluation. [DiscMaster item 34325](https://discmaster.textfiles.com/browse/34325)

The installer includes `VCADD.pdf` and WinHelp. `7z x VCadd.exe` exposes these files and the compressed installer payload for reading offline. On a period Windows machine run the original self-extractor, install to a writable folder, start `VCADD32.EXE` and choose **Try**. This session verified Wine 11.0 and used the earlier screening installation for the application files after the fresh installer under Wine stopped with a `GetModuleFileName()` path error.

For full editions, WinWorld indexes the original Numera 1.0 disks and 1.1/1.2 upgrade disks. A secondhand Corel Visual CADD program listing surfaced in eBay search, with the precise retail build and licence status unverified. A contemporary review identifies the Corel Windows release. The current full release and its licence are available through TriTools. An authenticated historical 2.04 retail download was not located. [WinWorld 1.x](https://winworldpc.com/product/visual-cadd/1x), [eBay Corel CAD listings](https://www.ebay.com/shop/corel-cad?_nkw=corel+cad), [1997 Corel retail review](https://www.worldradiohistory.com/UK/Personal-Computer-World/90s/PCW-1997-01-S-OCR.pdf#page=140), [TriTools full-release installer](https://tritools.com/v9_demo.php), [TriTools ordering](https://visualcadd.net/order/order.php)

## Tested private Wine installation

The session's prepared runtime is in `~/tmp/oc-try-visual-cadd`. Inside it, `wine-cad/drive_c/Corel/Visual CADD` is the installed program and `wine-cad/drive_c/CAD` is the scratch drawing folder. `boxed-fonts.conf` limits host fonts to Liberation and DejaVu. A short font list and the bundled TrueType fonts copied during screening were used in the successful configuration.

The [launcher](run-wine.sh) accepts a prepared job directory, an assigned hidden display number and optionally a Windows drawing path. Start Xvfb with `-screen 0 1280x900x24 -nolisten tcp -extension GLX` and run Openbox on that server before calling the launcher. Disabling GLX avoided a local Xvfb graphics-driver crash. Use a free, assigned display number. The launcher uses a network-isolated bubblewrap container with one writable job directory and one hidden X socket.

```sh
notes/run-wine.sh ~/tmp/oc-try-visual-cadd 717 'C:\CAD\LINE.VCD'
```

The example assumes hidden display 717 is running. Click **Try**. Type `ZA` to fit the drawing. Wine's 32-bit subprocess was killed by a syscall filter in the managed Codex sandbox. The successful runs used approved host execution with the launcher supplying the narrower filesystem, network and display isolation. On a normal host shell, run the launcher directly.

To restage the working application, read from the screening master under `shared/screening/cad-screen/box/pfx` and copy into a job-owned prefix. The working copy used the installed `drive_c/Corel/Visual CADD` directory, the bundled Borland and helper DLLs referenced by its `Setup.log`, the five installed fonts under `drive_c/windows/Fonts`, and the screening evaluation's PreviewSoft files and settings. The registry scope used was the application's `HKCU\Software\Corel\Visual CADD`, `HKCU\Software\PreviewSoft` and `HKLM\Software\Wow6432Node\Corel\Visual CADD` branches. The session's staged registry is private working material. A previously started trial retains its own evaluation period. A fresh Wine prefix needs a completed `wine wineboot --update` before running the application.

If the launch is successful but the window parts overlap, bring up a window manager on that hidden display, maximize the application and redraw. Enable **Utilities > Settings > System** point displays if your standalone point does not appear. The project's earlier screening reported startup with `FEWFONTS=1`; a large list is best avoided.

## Common file-dialog crash and compatibility fix

The unmodified Wine 11.0 i386 `comdlg32.dll` crashed at Save, Save As and Open in this setup. Its Explorer-style dialog calls Visual CADD's custom hook before the shell browser is initialized. The hook submits an OK command with a folder name, and Wine handles it before its browser exists. The crash was reproduced with the line drawing, and the Wine trace showed the nested `FILEDLG95_OnOpen` call during `CreateTemplateDialog`. Changing the Windows version was unsuccessful in earlier screening.

The [patch utility](patch-wine-dialog.py) creates a separate copy of the exact Wine 11.0 i386 DLL used here. It skips an OK request during this initialization interval and leaves ordinary file selection enabled afterward. Visual CADD's EXE and its trial mechanism are untouched. The DLL has an exact checksum check because its code offsets are specific to this distribution build.

```sh
python3 notes/patch-wine-dialog.py \
  /opt/wine-stable/lib/wine/i386-windows/comdlg32.dll \
  ~/tmp/oc-try-visual-cadd/compat-comdlg32.dll
```

When restaging from scratch, after Wine setup and with its programs stopped, also copy that DLL to the working prefix's `drive_c/windows/syswow64/comdlg32.dll`. The launcher makes the same private DLL available at Wine's library path within its container. The host installation stays outside these changes. This version recovered ordinary Save As, Open, Load/Save Symbol, Load/Save Attribute, Load/Save Style and Plot to File during testing. Some of Visual CADD's additional controls at the bottom of the standard picker are visually clipped by Wine.

With unmodified Wine, a useful fallback is to pass a full native filename as the only argument. If the file exists, it opens. If the directory exists but the file does not, type `LS` and draw in the named document, then press Ctrl+S. The fallback saved and reopened the 2.0.4 line. Choose the pathname carefully since Ctrl+S writes there.

## Verified coverage

- Native VCD write and reopen in 2.04, including after restarting Visual CADD. Ten original 2.0.4 drawings with pictures. The 2.0.1 bundled default and a 1.2 drawing from the 1995 disc opened in the 2.04 editor. The 1.2 sample is kept apart from the published specimens. [DiscMaster 1.2 compatibility sample](https://discmaster.textfiles.com/view/6129/WINDOWS95_1.bin/utils/vis_cad/vcadd.1/HOUSE.VCD)
- Save As showed VCD, Generic CADD GCD, AutoCAD DWG, AutoCAD DXF and placeable WMF. Open showed VCD, GCD, DWG, DXF and All Files. GCD 6.0 and both AC1009 formats reopened as CAD drawings. The WMF replay is from ImageMagick.
- Plot to File produced HP-GL with the default HPGL drivers and the file/date stamp disabled. HP2xx reopened that plot and used pen 5. The separate printer-driver route and physical plot hardware were outside the run.
- The built-in WinHelp viewer opened the Single Line topic. The printed manual was read for the broader workflows, including digitizer, OLE, reference frames, other dimension modes and font conversion. Those facilities were documented from the manual and factory menus. The live checks focused on drawing, zooming, scripts and aliases, annotation, areas, symbols, attribute and style files, and drawing exchange.
