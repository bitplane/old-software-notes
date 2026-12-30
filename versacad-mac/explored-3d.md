# Versacad3D Deutsch (VersaCAD Macintosh 2.1): what has been explored, 29 December 2026

## For the writer
- **It starts, turns a 2D drawing into a model, saves, and the saved file opens again after an emulator restart.**
  At 256 colours. No key or serial prompt, no trial limit seen.
- **It is not a solid modeller.** It has no drawing or editing tools at all: no tool palette, no Bearbeiten menu.
  A model is made by **opening a 2D drawing**: each object is either raised between its "Z unten" and "Z oben"
  (extrusion) or swept round an axis (revolution), chosen in the Öffnen dialog under "Optionen…".
  Heights are therefore given in the 2D program. After that only camera, display style and output.
  (From the menu, dialog and string resources, and matched by everything seen on screen.)
- Traps: (1) With the default colour 255 "Oberfläche" paints a solid black shape; draw in another colour before using
  it (other colours not tried). (2) The import options **stay as last set** until the program quits (a second open
  kept "Rot. Winkel 180"). (3) The first view fits the flat outline, so tall models are cut off at the top: cmd-3.
  (4) In the 2D program, clicking "Default" after typing Z oben **throws the typed value away**; type, press Return,
  then draw. (5) A saved .3D file can list the (empty) names of drawings opened earlier in the same session.
- box3d, ext-z40, rev-180 and shapes .3D were opened again after a restart. Zuladen and Hauptrichtung X were tried once each.
- Open, most useful first: Drucken Postscript; coloured models with Oberfläche/Lichtquelle; changing Z of an
  object that is already drawn (2D program; failed twice); Zwei Fenster; Kontur Rotieren about Y, Start Winkel,
  Max. Auflösung; Kamera Schwenk/Schritt in the other directions; whether text and points are imported; Apple menu.

30 December 2026, fourth round:
- Tried: after an emulator restart `ext-z40.3D` (wireframe box), `rev-180.3D` (half ring, still partly outside the window after
  one cmd-3) and `shapes.3D` (titled "shapes20"; six outlines with no visible height) opened. So reopening is now seen for these
  as well as box3d.3D.
- Still open (two parts of that run failed: the window sat 20 px low and menu and dialog clicks missed; no second try):
  coloured model with Oberfläche / Lichtquelle, Kontur Rotieren about Y and another Start Winkel, Zwei Fenster, saving EPSF
  again (done once on 29 December).

## How to start and drive it
As in `how-to.md` and the workshop note on Basilisk II. Memory: the program's SIZE asks 1500 K / 1200 K minimum; it
was run with 4000 K (patched into the SIZE resource of my copy; 1500 K not tried). Start: Finder, open VersaCAD,
select "Versacad3D Deutsch", cmd-O, wait 30 s: an "untitled" window and the menus Ablage, Kamera, Zeichnungs Art,
Einstellungen. The requirement text in the program: "VersaCAD 3D benötigt Farbe, Mat. Koprozessor und System
Version 6.0" (alert string, not provoked). Scripts used: `tools/3d/` (a.sh resumes, acts, pauses).
Trap for scripts: on a second emulator start the Basilisk window sat 20 pixels lower (all y + 20); xdotool clicks
then miss without any error. Take a screenshot after every start. The long runs that hit this saved empty models.

## Recipe: from 2D to 3D
1. 2D program: Paletten > Attribute (cmd-P). Click the "Z oben" field, cmd-A, type the height, Tab, "Z unten",
   then Return. Draw. Save. (New objects get these heights; verified in the file bytes: 20/0, 40/0, 20/10.)
2. Quit, start Versacad3D, cmd-O. Select the drawing, "Optionen…", choose, "OK", "Öffnen".

## Menus (lists from the MENU resources)
### Ablage
- [x] Öffnen… (cmd-O): lists 2D drawings and .3D files. Checkbox "Zuladen", button "Optionen…", "Abbruch".
- [x] Sichern… (cmd-S): "Save drawing as:", offers "Versacad3D.3D". Wrote a file of type `3D  `/`VC3D`; opened again
  after a restart with the same camera view.
- [x] Sichern als 2D File…: "Save 2D file as:", offers "versacad3D.2D". Wrote a `2D  `/`VCAD` drawing (4480 bytes from
  the box). Not opened again in the 2D program.
- [x] Sichern als EPSF File…: "Save EPSF file as:", offers "versacad3D.ps". Wrote a TEXT file beginning
  "%!PS-Adobe-2.0 EPSF-2.0", "%%Creator: Hoops Graphics Software". See format-3d.md.
- [ ] Drucken Postscript (cmd-P). From the program's strings: "AppleTalk muß ausgeschaltet sein wenn die
  Druckerschnittstelle benutzt wird." (PostScript goes to a serial printer port.)
- [x] Beenden (cmd-Q): quits without asking, also with an unsaved model open.

### Kamera
- [x] Zoom rein (cmd-1), Zoom raus (cmd-3): bigger / smaller.
- [x] Schwenk Links (cmd-4): turns the view round the Mittelpunkt (one step, "Schwenk Schritt" 18).
- [ ] Schwenk Rechts (cmd-6), Unten (cmd-2), Oben (cmd-8)
- [x] Schritt Links (cmd-J): ten presses moved the picture a little to the right ("Verschiebe Schritt" 1).
- [ ] Schritt Rechts (cmd-L), Unten (cmd-K), Oben (cmd-I)

### Zeichnungs Art (the current choice is greyed)
- [x] Drahtmodell (default): all edges, nothing hidden.
- [x] Oberfläche: filled faces, hidden parts removed, no edge lines. Black for colour 255 (shots/3d/render.png:
  top left Oberfläche, top right Lichtquelle, bottom Lichtquelle + Perspektive).
- [x] Lichtquelle: lit faces; on the black box only a faint dot pattern on one end face.
- [x] Perspektive: converging edges. [x] Isometrie (default): parallel projection.

### Einstellungen
- [x] Voreinstellungen...: "Ansicht" X Y Z (camera position), "Mittelpunkt" X Y Z (point looked at), "Schwenk Schritt"
  18.0000, "Verschiebe Schritt" 1.0000, OK / Abbruch. For the box: Ansicht -18.014 -61.444 155.763, Mittelpunkt
  108.000 112.000 0.0000. Typing Ansicht 108, -88, 0 moved the camera; the box was then seen nearly from the front,
  tilted a few degrees (up direction apparently kept).
- [x] Fenster > Ein Fenster, Vier Fenster: four = plan view top left, camera view top right, front bottom left,
  side bottom right.
- [ ] Fenster > Zwei Fenster

## Import options ("Optionen…" in Öffnen; defaults shown)
- [x] "Z Koordinaten aktiv" (on): extrusion from Z unten to Z oben. Rectangle -> box, circle and ellipse -> open
  cylinder of facets, polygon -> prism, arc -> curved wall, line -> flat face. Rectangle's
  top and bottom are filled faces too; whether circles get lids was not checked in Oberfläche.
- [x] "Kontur Rotieren": then "X Achse" (chosen) / "Y Achse" / "Z Achse" (greyed here), "Segment Anzahl" 32,
  "Start Winkel" 0.0000, "Rot. Winkel" 360.0000. The rectangle 55..161 x 80..144 about X gave a ring (tube);
  Rot. Winkel 180 gave half of it.
- [x] "Hauptrichtung X Achse" (default Z): the box was then drawn elsewhere in the window, partly outside it; which
  drawing axis goes where was not worked out.
- [x] "Zuladen" (checkbox in Öffnen): adds the drawing to the model on screen instead of replacing it. box-z40 added
  with Objekt Versatz Z 100 (and Hauptrichtung X still set): two bodies; the title becomes the added name (same
  sheet, bottom). The camera is not refitted; cmd-3 did not bring both fully into view.
- [x] A drawing with Z 0/0 gives a flat outline (testdata/3d/box-flat-in-3d.png).
- [ ] "Hauptrichtung" Y, "Objekt Versatz" X and Y, "Max. Auflösung" (20), "Segment Anzahl" other than 32
  (tried to save one with 8, but the script's clicks missed).

## Test files and format
`testdata/3d/` (own README), `format-3d.md`, `tools/read_3d.py`.
Reader output on the test files:

```
box3d.3D: 6 polygons, x 55..161, y 80..144, z 0..20
   segments: /include library/object box20
ext-z20.3D: 6 polygons, x 55..161, y 80..144, z 0..20
   segments: /include library/object box-z20 box20 shapes-z20
ext-z40.3D: 6 polygons, x 55..161, y 80..144, z 0..40
   segments: /include library/object box-z20 box-z40 box20 shapes-z20
rev-180.3D: 128 polygons, x 55..161, y -144..144, z 0..144
   segments: /include library/object box-z20 box-z40 box20 shapes-z20
shapes.3D: 76 polygons, x 29..235, y 49..170, z 0..20
   segments: /include library/object box-z20 box-z40 box20 shapes-z20
turn-360.3D: 128 polygons, x 55..161, y -144..144, z -144..144
   segments: /include library/object box-flat box-z20
```
