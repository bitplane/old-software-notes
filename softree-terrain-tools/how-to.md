# Reproducing the Softree Terrain 98 session

## Tested setup

- Distribution `ter311.zip`, SHA-256 `9306004cc66d5d982ba2f0f2b236acb06d5ec03f294061743763ece1f9f00e3f`.
- `7z x terrain.exe` recovered the InstallShield launcher and its cabinets. The launcher `SETUP.EXE` and the editor are 16-bit Windows executables. Unshield can list the inner InstallShield cabinet for help and sample inspection.
- Wine 11 on the initial hidden display gave ShellExecuteEx failures on the self-extractor and Win16 launcher despite a private prefix. The working route was a private copy of Windows 3.1 with VGA at 640 × 480, mounted as a directory in DOSBox-X. DOSBox 0.74 also opened the installed program and produced print output.
- Run `WIN SETUP.EXE` from the cabinet-extraction directory within the guest. Choose Typical, Metric and the default installation directory `C:\Terrain`. Leave the password field empty. Restart Windows, make `C:\Terrain\Bin` current, and run `WIN TERRAIN.EXE` from DOS. The About box reports Terrain 3.111B, copyright 1992–2000 Softree Technical Systems Inc.
- The DOSBox-X settings were `machine=svga_s3`, 32 MB emulated RAM, `core=normal`, `cputype=486`, video output `surface`, and 40,000 fixed cycles for the installer or 70,000 fixed cycles for the editor. Audio was disabled. The window ran on a private X server with `-extension GLX` because the default host GLX initialization crashed Xvfb.
- Pointer movement injected from the host into this guest was unreliable under both tested DOSBox versions. Use the keyboard routes below for reproducible captures. This observation concerns the hidden test setup. The menu and dialog procedures are also usable with the mouse in a normal Windows session.

## Keyboard shortcuts used for replay

Start with the Plan active. `Alt+F, O` opens, `Alt+F, A` saves under a name, `Alt+F, C` clears, and `Alt+F, I` imports. Wait for each dialog or title to settle before entering the next command. Some opens in the guest took several seconds. **Tab** cycles features and **Ctrl+N** cycles the points of that feature. **Shift+arrows** pan. **Alt+V, Enter** enters the active window options. Use **Home, Shift+End** before typing a replacement scale. In the coordinate dialog **Alt+A** advances to a new point, **Alt+D** deletes the current one, and **Tab** to **OK**, then **Space**, closes that dialog without adding another row. On a clean dialog the **Keyboard** button is seven Tab presses after the editable feature name, or eight if Breakline has exposed Spacing.

For the print test, install the Windows **Apple LaserWriter** driver and assign it to **FILE:**. Activate Plan, choose **Print Active Window**, pick **No** for montage, accept the print dialog, and enter a short filename in the Windows **Print To File** prompt. A PostScript interpreter can check the resulting output.

The final assets are under [testdata](../testdata/README.md). The original ZIP, its samples, and the workspace's shared setup files were used read-only.

## Edition and import checks

- The version-9 `EXCAV.TER` from the installed modelling tutorial opened with its saved layout and contours after choosing **No** at the prompt to enter Demonstration Mode. **Yes** opens with the unlicensed function groups disabled. Earlier Terrain versions were not available for a UI check.
- In that demo session, **File → Clear** followed by re-importing the original GROUND coordinate data let the editor generate triangles and one-metre contours from Z 10 through 27. **Save As** refused the new model with “Demonstration mode: save not allowed.” [Contour test in the editor](contours-demo.png)
- Two original ASCII DXF inputs shared one layer table, a LINE with end elevations 12 and 21, and a POINT at elevation 17. The headers advertised AC1009 and AC1014. Both imported, preserving the LINE and point elevations. This probes a limited entity subset regardless of the DXF version name.
- The saved full-function freeware drawings, layouts, symbol and line tables, and print output were checked before testing the demo session. Volume calculation and the optional RoadEng modules are documented from Help.

## Scripted drawing (fine set, 2026-12-31)

DOSBox-X with `autolock=false` did not move the Windows arrow, so everything is by keyboard. Write ASCII files (`line-0,0,X,Y,Z,comment`), then **Alt+F, C** and `n`; **Alt+F, I**, Home, Down, Return, the path; **Alt+F, A**, the path, Return (Return again to overwrite). Import selects every imported feature: to change one, **Alt+E, S, N**, Tab ×4, Space (Un-Select All), Tab ×2, Space, then **Tab** to pick a feature. **Ctrl+L** opens colour, line type, symbol, hatch (Tab between them, Down or End/Up to choose). In **Ctrl+E** the order is Display, Connected, Elevations, Breakline, Negative Area, OK; unticking Elevations removes Breakline from it. In **Reverse/Close** focus starts on OK and Shift+Tab goes to Close, then Reverse. **Alt+E, M** then Down ×5 Move/Size/Rotate, ×6 Shuffle, ×9 Reverse/Close, ×10 Interpolate, ×11 Shape, Return.

