# Recording the WinRail tutorial

The 5:34 film uses the real WinRail 5.0 Demo interface on a 1280 × 800 hidden X display. The original [film plan](../plan/README.md) has the [launcher](../plan/run.sh), its setup files and the manual [rehearsal steps](../plan/steps.md). The film shows the eight-piece approach, a ramp created from it, two level track pieces, and placement of the prepared LANE01 scenery part. The opening shot was filmed last, from the saved plan reopened in a fresh WinRail process.

Start the launcher in blank mode in a private runtime folder. Give it an assigned Xvfb display number and the local Wise archive. Dismiss the startup dialogs, maximize the 2D window and leave the stock H0 library selected. Use that display for capture. The capture process needs the same Xvfb IPC namespace for shared-memory recording on this host.

From the film directory, with a private working directory set as `film_work` and an assigned display number set as `film_display`:

```sh
python3 tools/take.py "$film_display" "$film_work/footage" {2..13}
python3 tools/speak.py /path/to/workshop/shared/voice/speak "$film_work/voice"
```

The take saves `C:\DRAW\OVERPASS.RAL`. To capture shot 01, restart WinRail and open that drawing. In the 3D viewer hide **Landschaft**, switch off **Gesamtansicht** and set Zoom with **Home**, **Right**. Set X rotation to 78°, Y to 0° and Z to 18°. Pan to center the two abutments and the truck as shown in the [reopened 3D picture](../../testdata/pictures/OVERPASS-3D.png). Keep the viewer at its default size.

```sh
python3 tools/take.py "$film_display" "$film_work/footage" 1
python3 tools/render.py "$film_work/footage" "$film_work/voice/narration.wav" \
    "$film_work/edit" "$film_work/winrail.mp4"
```

The [narration script](../script.txt) gives the film timestamps. [Narration cues](narration.tsv) give the individual line offsets from the start of each scene. The cut uses a closer view for the height dialog, the first joints, the track length and the clearance note. It keeps the original 30 fps pointer movement. The mix targets −16.5 LUFS.

To make graphics exports without embedding a source path in the metafile descriptions, choose **Datei → Neu**, then **Datei → Hinzufügen…** and select the saved RAL. Accept the imported layout at its saved position by clicking blank paper with the arrow. Keep layers 000 and 001 visible and leave article and height labels hidden. Run the exporter with the host path to the private WinRail DRAW directory, as in the example below.

```sh
python3 tools/exports.py "$film_display" "$film_work/runtime/box/pfx/drive_c/DRAW" OVERPASS \
    BMP PCX JPG PNG WMF EMF
```

For DXF, reopen the native RAL and enable layer 001 explicitly before running the same exporter with `DXF` as the only format.

[Preview rendering](previews.py) uses Pillow for the three standard rasters, headless LibreOffice Draw for WMF and EMF, and ezdxf with Matplotlib for DXF. The tool also decodes WinRail’s one-plane, packed 24-bit PCX. The decoded picture matches the PNG export pixel for pixel.
