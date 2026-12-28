# Running the WinRail 5.0 Demo package

The workshop copy is `original/winrail/winrail.exe`, SHA-256 `95adff8191042d7f204a3ef533095207f15c5192a48d225504a545c2156e5803`. The download is a 16-bit Wise installer. Its extracted `WinRail.exe` has a PE32 GUI header. The installer specifies Windows 95 or NT with the Windows 95 shell. The manual also lists 98, Me and 2000. The About dialog shows **WinRail Version 5.0**, shareware, and copyright 1993–2001 Gunnar Blumert. The supplied WinHelp header is dated 8 June 2001.

The archived installer produced a Wise error under Wine and recorded *Die Installationsdatei ist beschädigt!* in its installation log. [exwise](https://github.com/lmop/exwise) unpacked the Wise payload. The DEFLATE members checked against their stored CRCs. The [local unpack helper](unpack.py) repeats the extraction for this exact archived file and restores the program filenames from the installer script. It writes into a new directory. It extracts the runtime, demo library and sources, example plans, and user documentation without running the installer. The 2001 `readme.txt` is about upgrading and keeping `Bestand.DBF`. No time limit or key prompt appeared in the readme or the successful run. The tested demo presents the shareware About window at both ends of a session.

## Wine setup

Use a private Wine 11.0 WoW64 prefix and a hidden X11 display. The successful workshop run mounted only the Wine and host runtime, that X socket and the job directory in a network-isolated bubblewrap container. It used Liberation fonts and removed the default Z: mapping. The managed shell could start Xvfb, but its Wine setup left SysWOW64 empty. The supported workshop Wine launcher succeeded with the private container.

For a new prefix, initialise it with `wineboot -i` and let it finish before copying files. In the following commands, `WINEPREFIX` is an absolute path to that private prefix, `notes` is this notes directory, and `INSTALLER` is the local archived installer path.

```sh
python3 notes/unpack.py "$INSTALLER" "$WINEPREFIX/drive_c/WinRail"
mkdir -p "$WINEPREFIX/drive_c/DRAW"
settings='HKCU\Software\Blumert\WinRail\5.0 Demo\Settings'
wine reg add "$settings" /v DefFileDir /d 'C:\WinRail\Gleisplaene' /f
wine reg add "$settings" /v DefLibDir /d 'C:\WinRail\H0' /f
wine reg add "$settings" /v 'Library file name' /d 'C:\WinRail\H0\Demo.blb' /f
```

The runtime needs a working default printer even for opening an empty plan. If the Wine environment already exposes a default printer, use it. For a private prefix with no printer, the tested file-only setup used the Ghostscript-distributed `ghostpdf.ppd` and Wine's preinstalled PostScript drivers. On the test Linux host the PPD was at `/usr/share/ghostscript/10.06.0/lib/ghostpdf.ppd`. Copy it to `archive.ppd` as shown below. `notes/wine-printer.reg` names the printer Archive and directs its output to FILE:.

```sh
for arch in w32x86 x64; do
    install -m 644 "$GHOSTPDF_PPD" \
        "$WINEPREFIX/drive_c/windows/system32/spool/drivers/$arch/3/archive.ppd"
done
cp notes/wine-printer.reg "$WINEPREFIX/drive_c/DRAW/printer.reg"
wine reg import 'C:\DRAW\printer.reg'
cd "$WINEPREFIX/drive_c/WinRail"
wine WinRail.exe
```

The default printer's file port prompts for an output path when printing. The printer name used in a saved plan may be queried again on reopen. Test a new drawing or the supplied example first. The application accepts a full RAL filename on the command line, or **Datei → Öffnen…** after the About dialog. The old Save dialog handled full paths correctly after Home then Shift+End cleared its filename field. Use its type dropdown instead of trusting the extension alone.

## 3D and Help

The first display worked for 2D with Xvfb's GLX disabled. For 3D, the successful Xvfb used Mesa software rendering with GLX enabled. On the test host, it needed Mesa's EGL vendor forced to avoid the host NVIDIA EGL crash at Xvfb initialization.

```sh
__EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/50_mesa.json \
LIBGL_ALWAYS_SOFTWARE=1 \
Xvfb :1701 -screen 0 1280x900x24 -nolisten tcp -noreset
```

Set `DISPLAY` to the running private display and use `LIBGL_ALWAYS_SOFTWARE=1` and `__GLX_VENDOR_LIBRARY_NAME=mesa` in the Wine process when appropriate for the host. Use an assigned free display number. The **Ansicht → 3D-Ansicht** check reopened SHED3D and used the X and Y rotation sliders to show its box. **Hilfe → Hilfethemen** displayed the bundled German contents in Wine Help. The manual and Help can also be read separately. HelpDeco rendered the Windows Help to RTF for searching, and the supplied Handbuch.rtf and Partcomp.rtf opened in LibreOffice.

The two supplied layouts, `Gleisplaene\3D-Demo.ral` and `Gleisplaene\3DDemo5.ral`, are byte-identical SWVer323 files. Both presented the original plan. Dismiss the conversion dialog, which marks a DM plan changed if you accept conversion into a different Windows currency. Keep the sample unchanged by discarding those changes when closing. The files share SHA-256 `cf5a2a69dec95cf73015ac22ab9d7252c3ab2b8444a637f9544e5b60224223c3`.

PartComp and the console PCC use `PCLib.dll`. The tested console command `pcc SHED.BDF` wrote a BLB in the same directory. From WinRail, loading that BLB and choosing **Element → Bauteile-Compiler starten** opened the adjacent BDF in the GUI compiler. Inventory editing created `Bestand.DBF` beside `WinRail.exe`. To check the fixture DBF, use a fresh copy of the working program directory, put that DBF there as `Bestand.DBF`, load SHED.BLB and open **Statistik → Bestand editieren…**.
