# Campus Draft and ZZ-Draft exploration checklist

**Evidence at startup handoff.** Checked items were exercised to the outcome stated. “Prompt seen” records a live tool selection whose geometry or other result still needs a test. “Resource” identifies a command or dialog from the app's own PRG/RSC strings. “Review” identifies a feature in the July 1988 ST-Computer review. All open items are available for execution by the exploration stages. The titles and exact selections in these notes refer to the running builds identified in [how-to.md](how-to.md). Screen coordinates are framebuffer pixels at 640×400. French and German editors share the same toolbar layout. Resource strings were extracted as working dumps in `shots/*.strings` under the job work folder.

## For the writer

**Corrections from the write stage** (see [review.md](review.md)): the Undo key does undo (all that the chosen tool drew or erased); the text eraser also works at the far end of a label; `keine` trim cuts the first line (confirmed); Output offsets are saved rounded down to whole mm (confirmed); French prompts of all toolbar buttons checked.

**Tried** (details and screenshots below): both editors' files, sheets, layers, units, merge, zoom window / full / redraw, grid, origin, endpoint snap, all twelve geometry tools, trim and fillet modes, copy/move/mirror/rotate (German), text, five dimension tools, hatching, symbol libraries, all eraser icons; in Campus Output the queue, list files, `Datei` output through `HPGL.SYS` and `MP3200.SYS`, parameters, FX80 printing, laser box, screen preview, `OUTPUT.SET`.

**Only from the program's texts** (no manual exists): `Vorheriges Fenster`, `Fenster verschieben`, `Verkettete Kreisbögen`, `modifiziere Text`, changing pen/style of existing lines, editing dimensions, `Neues Maß`, `Bemaßungswinkel`, `Flèche Indicative`, layer deletion, symbol eraser and sorting. Say that no way to call them was found. The ST-Computer review of July 1988 is secondary evidence.

**Open:** RS 232 C and Midi output; laser printing (no device emulated); French versions of transformations and trim modes; desk accessories; memory and three-way choice alerts.

**Traps**
- Monochrome (ST high) only.
- French release: booting with its `CONTROL.ACC` and `DESKTOP.INF` crashed under EmuTOS. Its Output has no screen driver and no working plotter driver (`TRACE.SYS` only shows a notice; German `SCREEN.SYS` and `HPGL.SYS` give `System Error!`), so no preview and no plot file in French. Preview French PLT files with German Campus Output.
- Coordinates are typed `x=..,y=..`; plain `20,30` gives no point. At full sheet, 2 mm text looks like a bow tie.
- Switching or ending a drawing may discard unsaved work after one yes/no question.
- Cutting and filleting depend on the clicked side and the `beide/erste/keine` mode.
- Output: remove a queue row by clearing the name (Escape, Return); the waste bin seemed to do nothing. Close box and `Ende` quit without asking.
- Output: printers need `Centronics`, not `Datei`; with no printer ready it sits on `BITTE WARTEN!`.
- Output: with `HPGL.SYS` a larger `Stiftgeschw.` gives a smaller `VS` (400/v).
- Offsets are saved in `OUTPUT.SET` as whole mm (seen once).
- Deactivated symbols are dropped from a library when it is activated (file shrinks): use a copy.

## Group 1. Startup, drawing files, layers and view

- [x] Desk menu `C A M P U S Info` / `ZZ-DRAFT INFO ..`. Opened Atari logo menu and selected the first item. Dialogs identify Technobox (April 1988) and Human Technologies (ZZ-Draft v1.0, April 1988). Return closed the dialogs. German · French
- [ ] Desk accessory slots 1–6 in the resources. Running GEM omits empty slots. The French disk supplies `CONTROL.ACC`. The EmuTOS run with the original accessory and `DESKTOP.INF` present got a bus error during startup. See [how-to](how-to.md).
- [x] `Datei > Neu` / `Fichier > Nouveau`. Dialog `Neue Zeichnung erstellen:` / `Nouveau Dessin:` has a base-name field, `Pfadname` / `Dossier`, paper A5, A4, A3, A2, and Abbruch / Annule or OK. Default was A3. Selected A5 on each edition and typed a distinct six-letter name. A5 was confirmed 210 × 148 mm. German · French · A5 sheet info
- [x] `Laden` / `Charge`. Closed each emulator, started a fresh process, selected its original DRA in the `ITEM SELECTOR`, then saw the drawing. Test result links are in [testdata](../testdata/README.md).
- [x] `Zuladen` / `Charge sur`. Seen in active-drawing menus. Resource status `Zeichnung zuladen`. Verified fixed-position overlay in the trial below. Merge of multiple source layers remains open.
- [x] `Sichern als` / `Sauve .DRA`. Confirmed each selector's prefilled A5 drawing name at root C:. Both wrote 84 bytes and reopened on restart. Resource replacement alert expects Non/Nein or Oui/Ja. German selector · French selector
- [x] `Plotdatei` / `Sauve .PLT`. Confirmed each selector's prefilled name at root C:. Both wrote 44 bytes and previewed in German Campus Output. German · French
- [x] `Datei > Ebenen > Aktivieren / Einblenden / Ausblenden` and `Fichier > Calque > Activer / Afficher / Cacher`. Review says nine layers. Created a second layer and cycled its visibility, confirmed by DRA and PLT saves. Main screen initially shows layer 1 active. Resource has `Ebene löschen:` as well.
- [x] `Ende` / `Quitte`. Both show in idle and active drawing menus. Resources include a drawing-close confirmation and a French save prompt. Checked German close confirmation after a deliberate edit, below.
- [x] Sheet information icon at (98,35). `Blattinformationen` lists name, active layer, sheet size, drawing size and free memory. For `LINEDE.DRA` those were layer 1, 210 × 148 mm, 60 bytes and about 3 MB free. Dialog
- [x] View icons (23,35), (48,35), (73,35). Zoom window: two clicks; the tool stays active, so two more clicks zoom further. Scroll_Lock (Atari Undo) ends it. (48,35) left = full sheet; (73,35) left = redraw. Right click on each of the three, zoomed or not, and on the sheet while zooming: nothing seen. `Vorheriges Fenster` and `Fenster verschieben` are PRG strings; no way to call them found (icons, right click, F1-F5). A key such as F1 or an arrow opens `Kommando :`. Zoomed
- [x] Construction setup icons (23,60), (48,60), (73,60). (73,60) is endpoint snap: highlighted, a click about 9 screen pixels from a rectangle corner started the line exactly on the corner; off, a click about 7 pixels away stayed there. Origin: cross marker, the x/y readout is then relative to it, and it stayed while drawing. Right click on grid and origin icons: nothing seen. (98,60) is blank. Not tried: resetting the origin, any setting for the snap radius. Snap and origin
- [x] Global units and decimal precision. `Global > Koordinaten` offers `keine / eine / zwei` and `Einheiten` offers `Millimeter (mm) / Zentimeter (cm) / Meter (m)`. French `Général > Point Décimal` offers `0. / 0.0 / 0.00` and `Unités` offers `Millimètre / Centimètre / Pouces`. German default is one decimal and mm. French default is 0.0 and mm. German menu · French menu
- [x] Supplied samples for reading only. German `ZEICHNUN.GEN` contains ATOM, AUDIDRAF, LOKDRAFT, MOTOR, PEGASUS, PLATINE, SCHILDKR, TELESKOP. French `DRA` contains MECA, ATARI, ELEC, MOTEUR, TELESCOP, with matched PLT in `PLT`. Checked small and complex examples and both directions of cross-edition loading, below. Random copyright or demo alert strings in a binary are insufficient to identify a disabled feature. Working DRA and PLT commands are demonstrated above.
- [ ] Program-level error and choice dialogs in resources. Verified no-sheet, invalid format, overwrite, close and wrong-resolution alerts below. The three-way create/load/exit choice and memory alerts remain resource evidence. French resource also has `CHOIX` with `Haut / Milieu / Bas` for menu placement. Record where it is triggered if found.

Menu evidence. German idle · German active · French idle · French active


### File, layer and view trials

- [x] **Merge.** On a French drawing with active layer 1 and layer 2 visible, chose `Fichier > Charge sur`, which showed `Chargement Dessin sur` and a `*.DRA` selector. The German-origin `RECT.DRA` appeared immediately at its own sheet coordinates, superimposed on the original lines. There was no placement prompt. Selector · Result
- [x] **Layers.** Choose `Activer` and type the number followed by Return in the top-row `Calque Actif:` field. Setting 2 when absent raised `Ce calque n'existe pas ! Voulez-vous créer un nouveau calque ?`. `OUI` created and activated it. Drew the horizontal line on 2. `Cacher` rejects the active layer with `Vous ne pouvez cacher le calque actif !`. Activated 1, hid 2, and compared the two saves. In French the indicators read `Actif`, `Caché`, `Affiché`. German equivalents are `Aktiv`, `Aus`, `An`. In French, activating 9 made the sheet information show `Calque Actif : Nr.9`; input 10 left the program at `Commande ?`. `Afficher` with 2 restored its line and marked it visible. DRA retained both layers, PLT omitted the hidden layer. Both French DRA variants reopened with correct visibility in German. Layer 9 information · Create · Cannot hide active · Hidden · Visible again · [Files](../testdata/README.md)
- [x] **Close while switching files.** German `Neu` and `Laden` over an existing sheet show `ZEICHNUNG BEENDEN: Möchten Sie die Zeichnung schließen` with `NEIN` and `JA`. `JA` proceeds. French `Charge` showed `QUITTE : Sauvegarde du dessin ?` with `ANNULE` and `NON` even when switching from the supplied sample. `NON` proceeds. Save needed changes before switching. German · French
- [x] **View icons.** Left (overlapping rectangles, 23,35) entered `Fenster setzen`. Click two opposite corners, releasing between clicks. Dragging once left the tool awaiting a second point. A comparison on the same geometry shows the enlarged view. The next icon (page, 48,35) restored the full-sheet view. The star icon (73,35) repainted without changing that view. The Atari Undo key (Scroll Lock in Hatari) cleared the zoom tool prompt while preserving the view. The Atari Help key (Print Screen in Hatari) opened the ordinary `Kommando :` field during that trial. `Vorheriges Fenster` and `Fenster verschieben` are resource strings. Undo trial · Help key trial · Zoom · Full sheet
- [x] **Raster, origin, snap.** Grid icon (23,60) opened the inline `Raster>1.65 mm:` field at the full A5 view. Clear the field and enter e.g. `10`, Return, to show a 10 mm dot grid. The crosshair follows grid positions. Click the grid icon again to turn it off. Origin icon (48,60) prompted `Ursprung setzen (r)`. Click a drawing point, which becomes (0,0) and has a small cross marker. This snapped to the grid while the grid was active. The crosshair icon (73,60) toggled highlighted/unhighlighted without a numeric field. Right-clicking this toolbar icon had no observed effect. Raster prompt · Grid · Origin · Snap active
- [x] **Cross-edition loading and samples.** German opened French `LINEFR.DRA`, and French opened German `LINEDE.DRA`. French also opened supplied `ELEC.DRA` (5,952 bytes) and `ATARI.DRA` (35,508 bytes) after entering `C:\DRA` in the selector. German drew the supplied `ATOM.DRA` (5,348 bytes) and began rendering `PLATINE.DRA` (100,864 bytes) from `C:\ZEICHNUN.GEN`. German ATOM · German PLATINE loading Complex sheets repaint progressively, starting with some symbols, so wait until the menus and complete drawing return. French opening German · German opening French · ELEC progressive load · ATARI progressive load
- [x] **Selector entries.** Use Escape in the focused `Selection` field to clear its value, type the whole Atari name e.g. `RECT.DRA` (8.3), and click `OK`. This was tested in the EmuTOS selector for both save and load. Save selection
- [x] **Coordinate display.** German `keine` showed whole numbers, `zwei` showed two decimals, and `Zentimeter` divided the numbers by ten. At the same point x/y changed from 141.47/162.98 mm to 14.15/16.30 cm. French `0.00` and `Centimètre` behaved similarly, with 83.09/81.44 mm turning into 8.31/8.14 cm. French `Pouces` gave 3.3/3.2 at one decimal. German Meter gave x:0.0 y:0.0 at the tested point with one decimal. French inches · German metres German whole · German mm · German cm · French mm · French cm
- [x] **Alerts.** Clicking the Segment icon before loading or starting a sheet showed `Bitte erst eine Zeichnung laden oder neu erstellen !`. A plain text file named `BAD.DRA` reached the format check and showed `Die ausgewählte Zeichnung entspricht nicht dem CAMPUS Draft-Format!`. Saving a changed local copy under its existing name offered `Nein` and `Ja` for overwrite. Chose `Nein`. `Datei > Ende` then asked whether to close, even with the newly drawn second line still unsaved. Confirming `JA` in another edited disposable session returned to the GEM desktop. Desktop No sheet · Bad format · Overwrite · Close
- [x] **Wrong display mode.** Hatari RGB produced `PROGRAMM-ABBRUCH: Die Auflösung entspricht nicht dem ATARI Monochrommodus !`. Switch to ST high-resolution monochrome before starting. Alert

## Group 2. Geometry and pen settings

The observed German primary-click prompt for each located tool is illustrated here. The same region of the French screen uses the same icons. `(a)` and `(r)` appear in point prompts and are worth testing with numerical input. Discover keyboard entry and alternate/right-click functions as part of this group.

| Set | x23 | x48 | x73 | x98 |
| --- | --- | --- | --- | --- |
| y94 | Strecke / Segment | Polygonzug / Segments Chaînés | Rechteck / Rectangle | Trimmen / Raccord |
| y119 | Vollkreis / Cercle | Kreis gegen Uhrz. / Arc Sens Trigo. | Kreis d. 3 Punkte / Arc par 3 Points | Abrunden / Arrondi |
| y143 | Parallele / Segment Parallèle | Lot / Perpendiculaire | Tangente / Tangente | Normale / Segment par Centre |

- [x] `Strecke : Startpunkt (a)` and `Endpunkt (r)` / `Segment : Point de Départ (a)` and `Point d'Arrivée (r)`. Clicked (250,165) then (510,280) on a blank A5 page. Right-click returned to start-point prompt. Saved and reopened both editions. Drawing evidence in [testdata](../testdata/README.md).
- [x] `Polygonzug`, `Rechteck`, `Vollkreis`, `Kreis gegen Uhrz.`, `Kreis d. 3 Punkte`: all drawn, see the trials below. Only `Verkettete Kreisbögen` / `Arcs Multiples` is open (next item: no way to call it found).
- [x] `Trimmen`, `Abrunden`, `Parallele`, `Lot`, `Tangente`, `Normale`. Each produced geometry in the trials below. Tangent error and trim/fillet constraints exist in the resources.
- [x] `Global > Trimmen/Abrunden` `beide / erste / keine` (tick shows the mode) and `Abrundungsradius`; French `Général > Raccord - Arrondi` `Les 2 / Le 1er / Aucun`. Default `beide`. **Trim:** `beide` cuts both lines at the crossing, keeping the clicked sides; `erste` cuts only the first; `keine` also cut the first (seen once). **Fillet:** `beide` cuts both and adds the arc; `erste` cuts the first only; `keine` adds the arc and leaves both lines whole. French choices not exercised. Trim erste/keine · Fillet keine
- [x] `Global > Liniendarstellung > unsichbar / sichtbar` and `Général > Epaisseur Plume > Invisible / Visible`. Toggles true-width preview. Default hidden. The German menu spells the first selector `unsichbar`. German · French
- [x] `Linie > Art` / `Ligne > Type` six visual styles. `Stiftnummer` / `Plumes` sets pen. Default top style was solid. Review lists four widths, 0.25, 0.35, 0.5 and 0.7 mm. Tested all six and changed pen from 3 to 4. Attribute changes to existing lines remain open. German · French


### Geometry and stroke trials

- [x] **Typed positions.** At a point prompt, start typing `x=20,y=30`; the inline `Kommando :` field appears. Return commits the point. `(a)` refers to absolute coordinates and `(r)` refers to the previous reference point. For a segment, `x=20,y=30` at `Startpunkt (a)` and `x=80,y=0` at `Endpunkt (r)` created exact endpoints (20,30) and (100,30) mm, verified in the saved records. Plain `20,30` and `a20,30` returned to the same prompt without a point. Right-click on the sheet restarts the current tool's point sequence. Typing · Endpoint prompt · Result · [COORD files](../testdata/README.md)
- [x] **Rectangle.** Click diagonally opposite corners at `1.Eckpunkt (a)` and `2.Eckpunkt (r)`. The editor loops for further rectangles. The four lines are separate native segment records. Second-corner prompt · [Reopened fixtures](../testdata/README.md)
- [x] **Full circle.** Click the centre at `Mittelpunkt (a)`, then a circumference point at `Radius (r)`. Second point · [Reopened fixtures](../testdata/README.md)
- [x] **Counterclockwise and three-point arcs.** Row 2 icon x48 takes centre, start, end, in that order. Clicking right of centre then above creates a 90° counterclockwise quarter. Row 2 icon x73 takes start, a point on the arc, then end. Left, top, right made the clockwise top half. The latter leaves temporary X marks at picked points, absent from saved geometry. Centre arc · Three-point arc · [Reopened fixtures](../testdata/README.md)
- [x] **Trim.** Drew crossing vertical and horizontal segments. At `1.Strecke definieren (a)` clicked the horizontal segment left of the intersection, then the vertical one below it at `2.Strecke definieren (a)`. With `beide` two retained portions met at the crossing, removing tails on the far sides. Second segment · Result
- [x] **Fillet.** At the default 10.0 mm radius with `beide`, selected the two retained sides of another crossing, to the left on the horizontal and below on the vertical. `Abrunden` replaced the corner with a tangent arc and trimmed both extending portions. Changing `Abrundungsradius` to 12.0 mm kept that value on reopening the field. In `erste` mode, selecting the horizontal line first and the vertical second added the fillet, shortened the horizontal line and preserved the original vertical. The menu also accepted `keine`; its geometry was not exercised. Second segment · Both trimmed · Default radius · Changed radius · First line trimmed · Neither mode
- [x] **Parallel.** Select a line at `Strecke definieren (a)`, click the beginning of the offset segment at `Startpunkt (r)`, then click toward the intended end at `Endpunkt (r)`. On a rectangle the horizontal reference was at y=147 on screen. A start at (260,100) and end click (550,110) produced (260,100) to (550,100), just above the original. Reference · Endpoint prompt · Successful result
- [x] **Perpendicular.** `Lot` selects a line, then a new first point, then a projected end. A horizontal reference and start at (250,335) followed by an end click (430,180) drew a vertical line at x=250, to y=180. Start · End · Result
- [x] **Normal.** `Normale` selects a circumference point at `Kreis definieren (a)`, then takes a start and a projected end. Picking near the rightmost point of a circle and starting to its right produced a detached, nearly horizontal segment along the radial direction. Start prompt · End prompt · Result
- [x] **Tangent.** `Tangente` takes the circle, an exterior start, and a third click to determine the projected end. Choosing a circle near its right edge, then the exterior start (460,238) and end click (570,170), produced an angled tangent segment starting at the exterior point. The segment can be detached from the circle if its chosen endpoints fall outside contact. Start · End · Result
- [x] **Polyline.** `Polygonzug` takes a start and repeating ends. Typed absolute (25,30), then relative (75,0), (0,60), (50,20). The result is three ordinary joined segments. Click the tool again to start another chain. Result
- [x] **Stroke choices.** The first six horizontal strokes in `STYLES` demonstrate `Linie > Art` in menu order. `Stiftnummer` is the inline `Stift:` field, default 3. Entering 4 and drawing a seventh dotted stroke changed the saved pen field. `Liniendarstellung` toggles width preview. At full A3 magnification the 0.5 and 0.7 mm strokes both appear thin. Pen field · [Styles](../testdata/README.md)
- [ ] **Alternate geometry.** Right-click at the first prompt of the three-point arc left the same tool selected. Shift-, Control-, Alt- and double-left-click on its icon gave the same tool, and right+left did not select it. `Verkettete Kreisbögen` and operations for changing existing stroke attributes remain resource evidence. Mouse trials · Right click inside drawing


## Group 3. Transformations, text and symbol libraries

### Transformations

- [x] **Copy.** Select (98,179), `Kopieren: Bereich einrahmen`. Enclose the objects with two corner clicks. The second prompt is `Rahmen absetzen`. Then give source point 1, destination point 1, source point 2, destination point 2. The prompts are `1.Punkt definieren (a)`, `1.Punkt plazieren (a)`, `2.Punkt definieren (r)`, `2.Punkt plazieren (r)`. Equal source and destination vectors translate the copy. A different destination vector changes its scale and orientation. Two opposite rectangle corners and an equal destination vector copied it without distorting it. Frame · References, 4, 5 · Result
- [x] **Move.** Select (73,179), `Bewegen: Bereich einrahmen`, frame the objects and give the same four references in the same order. A changed destination vector moved and tilted the previously copied rectangle, and its former location was clear after repaint. Result
- [x] **Mirror.** Select (23,179), `Spiegeln: Bereich einrahmen`, and frame the objects. At `Spiegelachse definieren (a)`, click an existing straight line as the axis. Using the right side of the original rectangle added a reflected copy on the other side. Axis · Result
- [x] **Rotate.** Select (48,179), `Rotieren: Bereich einrahmen`, and frame the objects. Click the centre at `Rotationsmittelpunkt definieren (a)`. At `Anzahl Rotation:` enter the number of copies, then enter the angular step at `Rotationswinkel:`. Entering 2 then 45 made two counterclockwise copies at 45° and 90° and kept the original. Centre · Count · Angle · Result
- [ ] French PRG resources call these tools `Symétrie`, `Rotation`, `Déplacement` and `Copie`. The detailed trials above used the German editor.

### Text

- [x] **Single line.** Use `TEXT` (48,202) and click the insertion point at `Einzeiligen Text positionieren` or `Placez le Texte Simple`. At `Text:` or `Texte:` type a line and press Return. The tool is ready for another insertion point. At full-page scale the default 2 mm text looks like a bow tie. Zoom in to see the lettering. Entry · Result · [Reopened and zoomed](../testdata/LABELS-DRA.png)
- [x] **Appearance.** `Text > Texthöhe` or `Texte > Taille du Texte` opens an inline field in mm. Escape clears the previous number and Return accepts the new value. `Textwinkel` or `Angle du Texte` uses degrees counterclockwise. Entered 8 and 30. `Unterstreichen ein` or `Souligné Oui` underlines new text, and `kursiv` or `Italiq.` slants it. Defaults are 2 mm, 0°, upright, underline off, single line. Resources specify height above 1.0 mm. Height · Angle · Result
- [x] **Multiline.** Choose `mehrzeiliger` or `Lignes Multiples`, use `TEXT` and click the start. Return commits each line and prompts for the next. Return in an empty field finishes. The two lines `ONE` and `TWO` were entered at 8 mm, italic, underlined and rotated 30°. They use separate records in DRA and PLT. Continuation · Finished
- [ ] `modifiziere Text` is a PRG resource. Right-clicking the toolbar or a label yielded no editing prompt in the trials.

### Symbols

- [x] **Create or activate a library.** `Datei > Bibliothek > Erstellen / Aktivieren` or `Fichier > Bib.Symb. > Créer / Activer`. Tested in French. `Créer` opens a `*.SYM` selector. Confirming `MARKS.SYM` creates and activates an empty zero-byte library. Reopening the drawing and selecting `Activer` let us select the filled library, which showed `ELBOW` on opening `SYM`. Menu · Create · Activate · Reactivated
- [x] **Define a variable symbol.** `Global > Symbole > definieren` or `Général > Symboles > Définition`. At `Donnez le Cadre d'un Symbole Variable 1er Point (a)` click the first and second corners of a box around the geometry. Then give `Donnez le 1er Point de Ref.(a)` and `Donnez le 2ème Point de Ref.(r)`, and enter a short name at `Nom du Symbole:`. We clicked opposite endpoints of two joined lines and named the entry `ELBOW`. The program wrote the symbol to the library immediately. Box · Reference 1 · Reference 2 · Name
- [x] **Recall a symbol.** Click `SYM` (23,202) and then the entry in `Bibliothèque de Symboles:`. `Symbole 'ELBOW' Placer 1er Point (a)` and `Placer 2ème Point (a)` take two absolute destination positions. Matching the source vector preserves its direction and scale. Different vectors rotate and resize the insert. The tool repeats from the first point. Both recalled copies became ordinary line records and reopened independently of the library. [Open library](../testdata/MARKS-SYM.png) · Second destination · First insertion · [Reopened drawing](../testdata/MARKS-DRA.png)
- [x] **Remove a library entry.** `Global > Symbole > löschen` or `Général > Symboles > Détruit` opens the active library list. In French choose an entry and confirm `ATTENTION : Destruction de ce symbole ?` with `OUI`. The drawing kept its placed segments after deleting the work copy of the entry. Confirmation · Drawing afterwards
- [x] **Using supplied libraries.** The shipped files are German `DEMO.SYM` and French `SYM/EXEMPLE.SYM`. Activating the French example on the working drive compacted it from 23,282 to 10,610 bytes by dropping ten inactive entries. The nine remaining entries kept their order. The entry named `BOULON FIXE` also prompted for two placement points. Use a writable copy if you want to retain the distributed file. Activation selector · Nine active entries · Second placement point
- [ ] The PRG also mentions a separate sorting operation and clearing symbol status. Their invocation remains open.

## Group 4. Dimensioning, hatching and erasing

### Dimensions

All five primary icons were exercised in German. The inline `Maßeingabe:` proposes a string. Return accepts it. The field allows typing a replacement after Escape clears the proposal. The trials accepted the default labels. When they look like little bow ties, zoom in. Zoomed value · [Five labels in plot preview](../testdata/DIMS-PLT.png)

| Icon | Prompts and tested result | Evidence |
| --- | --- | --- |
| (23,237) | `Streckenbemaßung: Startpunkt definieren (a)`, `Endpunkt definieren (r)`, `Maß plazieren (r)`. Pick two endpoints then position the dimension line. Opposite top corners of a rectangle and a point above gave `87.7`. | Placement · Value · Result |
| (48,237) | `Bemaßung (Winkel innen): 1.Linie definieren (a)`, `Winkelbemaßung: 2.Linie definieren (a)`, `Maß plazieren(r)`. Click both edges then place the label within the angle. A horizontal and vertical edge gave `90.0`. | Second edge · Placement · Result |
| (73,237) | `Vollkreisbemaßung innen: Kreis definieren (a)`. Pick a complete circle and then a place for the label. Clicking inside gave an outside-label requirement in the alert. Clicking outside succeeded, drawing a line through the circle with an external `34.8` label. | Alert · Result |
| (98,237) | `Durchmesserbemaßung: Kreis/Maß definieren (a)`. Pick a circumference point at the desired diameter direction and accept the value. The trial displayed `34.8` on the interior diameter line. | Value · Result |
| (23,262) | `Radienbemaßung außen: Radius/Maß definieren (a)`. Click the arc near the intended leader direction and accept the radius. The trial gave `R7.8` next to a short arc. | Tool · Value · Result |

- [ ] Additional inside and outside circle/radius variants, `Bemaßungswinkel:`, `Neues Maß :` and French `Flèche Indicative` are resource evidence. The alternate invocations and existing-dimension editing remain open.

### Hatch

- [x] **Parameters.** `Schraffur > Winkel` and `Abstand` or `Hachure > Angle` and `Espacement` open inline fields. German defaults were 135.0° and 10.0 mm. Set 45° and 5 mm for the test. The resource alerts require 0° to below 360° and spacing at least 0.1 mm. Angle · Spacing
- [x] **Copy contours and execute.** `Schraffurkontur > Kopieren` or `Calque Hachure > Copie` takes two corners of a box. Enclose the original outlines. At `Schraffurkontur kopieren:`, copied curves appear dashed. Choose `Schraffur > Ausführen` or `Hachurage > Exécute`. Closed nested rectangles yielded a diagonally filled region with an empty island. The generated strokes go on the drawing layer, and the copied contour is left hidden in `Aus:S`. Copied · Hatched
- [x] **Edit or leave the working contour.** `Schraffurkontur > Bearbeiten` or `Calque Hachure > Traitement` made `S` the active layer and hid ordinary layer 1, with copied contours alone visible. `Schraffur > Abbrechen` or `Hachurage > Abandon` restored the previous drawing layer. Previously generated hatch remained. Editing S · Back to layer 1
- [x] **Clear the contour.** `Schraffurkontur > Löschen` or `Calque Hachure > Détruit` asks `Soll diese Ebene wirklich gelöscht werden!`. `Ja` removed the working contour and preserved the final hatch. HATCH and HATCLR show the same drawing with and without the working layer. Alert · [Reopened](../testdata/HATCLR-DRA.png)
- [x] **Erase the hatch.** The striped eraser at (23,320) opens `Schraffur löschen`. Click a hatch stroke to remove the whole hatch group. The original outlines remained. Erased

### Erasers and edits

| Toolbar | x23 | x48 | x73 | x98 |
| --- | --- | --- | --- | --- |
| y294 | `Bereich löschen: 1.Punkt der Box` | `Strecke löschen` | `Kreis löschen` | `Text löschen` |
| y320 | `Schraffur löschen` | `Strecke zwischen zwei Punkten löschen: 1.Punkt (a)` | `Kreis zwischen zwei Punkten löschen: 1.Punkt (a)` | `Bemaßung löschen` |

- [x] All eight buttons entered the listed prompts. Right-click in blank drawing space while using each left it at its first prompt. Initial and right-click prompts
- [x] The area eraser takes opposite corners and removed geometry inside the box on a disposable dimensioned rectangle. Clicking the inserted end of a rotated label with the Text eraser removed the complete line. Clicking the far end of that label had no apparent effect in the first attempt. Area eraser · Text eraser
- [x] **Segment and circular erasers.** On a reopened DIMS drawing with endpoint snap active, the two-point segment eraser removed the bottom edge after clicking both endpoints. The two-point circular eraser accepted opposite ends of the short arc, leaving the complementary longer arc in this input order. The standard circle eraser removed the full circle when clicked at the top of its circumference. The standard segment eraser removed the left side of the rectangle when clicked near its middle. Second point · Bottom edge removed · Circular result · Circle erased · Segment erased
- [x] **Dimension eraser and Undo.** Clicking the horizontal dimension label with the dimension eraser removed the label, arrows and extension lines while preserving the referenced top edge. Erasing the full circle separately left its dimension annotations in place. Pressing the Atari Undo key (Hatari Scroll Lock) after deleting the rectangle side cleared the active tool and did not restore the side. Dimension removed · After Undo
- [ ] Resources include pen and line-style changes on existing geometry, text and dimension edits, ordinary layer deletion, and a symbol eraser. Access paths for those commands remain open.


## Group 5. Campus Output / Output Version 1.2

Screenshots named `out-*.png` are in `screens/`. Tried in German unless French is named.

- [x] Start each `OUTPUT.PRG` with matching `OUTPUT.RSC`. German main window title `Campus Output`; French `Output Version 1.2`. Both show 20 numbered rows and five icons (top to bottom: printer, plotter, laser, screen, waste bin). German · French
- [x] `Campus > Output Info ...`. German box "CAMPUS Output (D)", Technobox Software GmbH, Kornharpenerstr. 122a, D-4630 Bochum 1, (C) April 88. OK closes it. Box. French Info box: the earlier session captured it (French).
- [x] Queue: one click on any row (empty or not; double not needed) opens the selector on `*.PLT`, the row's own name prefilled. Choosing a file fills or replaces that row. Rows keep their place, gaps allowed (rows 1, 2, 5).
- [x] Removing a row: click it, Escape to clear `Selection`, Return. The row is empty. `Cancel` leaves it unchanged.
- [x] Waste bin icon: clicking it, then a row, only opened the selector; a row cannot be dragged to it (the press on a row opens the selector at once). Right click and Shift-click did nothing extra. No use for the bin found.
- [x] Window close box: leaves Output for the desktop at once, no question.
- [x] `File > Ausgabeliste > Speichern` (name `TRIO.LST`): saved; saving again over it gave no question. `Neuanlegen` emptied all rows. `Laden` + double-click restored rows 1, 2, 5 exactly. LST = 20 NUL-terminated strings, one per row (empty row = one NUL), full paths like `C:\RECT.PLT`; the three-file list is 57 bytes. Saving an all-empty list: not tried. Menu
- [x] `File > Ende`, `Fichier > Quitte`: back to desktop, no question; both write `OUTPUT.SET` in the program folder.
- [x] `Schnittstelle > Ausgabekanal`: `RS 232 C`, `Centronics` (default, ticked), `Datei`, `Midi`; French `Options > Sortie`: `Modem`, `Imprimante` (default), `Fichier`, `Midi`. `Datei`/`Fichier` and `Centronics` tried. RS 232 C and Midi: not tried (no device). German · French
- [x] Driver menu `Treiber > Drucker / Plotter / Laser` (`Driver > Imprimante / Table Traçante / Laser ATARI`): each opens a `*.SYS` selector; the driver stays loaded. Go into `PRINTER`, `PLOTTER`, `LASER` by double-click. Printer drivers
- [x] Plot to file, `Datei` + `PLOTTER\HPGL.SYS`, plotter icon: one file per queued row, same name and folder, extension `.PLO`, existing file replaced without question. `LINEDE.PLO` 87 bytes HPGL (`PU`, `PD`, `SP`, `VS`, `LT`, 40 units/mm); line types come out as `LT 3,2.5`, `LT 4,2.5`, `LT 6,2.5`, `LT 2,2.0`, `LT 1,0.5` for menu styles 2-6.
- [x] Same with `PLOTTER\MP3200.SYS`: `.PLO` in another language (`M`, `D`, `J`, `B` commands, 10 units/mm).
- [x] `Parameter > alle Stifte / nur Stift 1`: with `nur Stift 1` every pen command is `SP1` (otherwise `SP3`, `SP4` as drawn).
- [x] `Parameter > Offset`: fields `x=` and `y=` (mm; Escape clears, Tab to y, Return). x=10, y=-2.5 moved all HPGL coordinates by +400 and -100 units. After quit and restart the dialog showed y=-3.00: `OUTPUT.SET` keeps whole mm only (seen once).
- [x] `Parameter > Stiftgeschw.`: `v =` field, default 120. **HPGL.SYS writes VS = 400/v, whole part:** v=40 VS10, 120 VS3, 200 VS2, 400 VS1, 1000 VS0.
- [x] `Parameter > Manuell`: tick; with it, plotter output stops between files with `Bitte neues Papier einlegen !` (OK continues). Prompt
- [x] Printer to file: `Datei` + printer driver gives `Der Ausgabekanal ist am ATARI nicht vorhanden!` with `Abbruch`, once for each queued file. Alert
- [x] Printer on `Centronics` with `PRINTER\FX80.SYS`, emulator's printer captured to a file: 236,196 bytes of Epson ESC/P (`ESC @`, `ESC 3`, `ESC Z` 240 dpi graphics) for three queued files, one job each. Decoded: full size 1:1, turned a quarter turn (the sheet's long side runs down the paper). Box on screen: `BITTE WARTEN!`, `Ausgabegerät: 'DRUCKER'`, driver and file names. With no printer attached it stayed on that box (waited over a minute). Box · Decoded pages
- [x] Laser: `LASER\SLM804.SYS`, laser icon: menu bar shows `Atari-Laser SLM804 auto`, box names `ATARI-LASER`, returned to the list after some seconds. No laser emulated, so nothing printed. Box
- [x] Screen icon: without a driver opens the `*.SYS` selector; double-click `SCREEN.SYS`, click the icon again. Every queued file is shown in turn, Return for the next, then back to the list. Preview
- [x] `OUTPUT.SET`: NUL-terminated strings: list file, channel (`0` parallel, `6` file), printer driver, plotter driver, laser driver, one more (empty in every run, probably screen driver), one-pen flag, x offset, y offset, speed, manual flag. Settings, ticks and the named list were restored on the next start (German, seen once). The French disk ships one naming `A:\SLM804.SYS`.
- [x] French `TRACE.SYS` as `Table Traçante`: plotting shows a text screen "Der Ausgabetreiber für CAMPUS-PLT-Dateien ist nur für folgende Geräte geeignet. HPGL kompatible, MP3200, HI80, HP7580, HP7475 z.B. HPGL.SYS ... Technobox Juni-1988"; Return goes back; no file. Screen
- [x] German `HPGL.SYS` in French Output 1.2: `System Error!` (second time seen), no file. So no way found to write a `.PLO` from the French release.
- [x] French `Paramètres`: `Toutes les Plumes`, `Une seule Plume`, `Origine du Tracé`, `Feuille à Feuille`, `Vitesse du Tracé` (dialogs: origin, speed, "en mm/sec"). Their effect on output: not testable in French (no working driver).
- [ ] Not tried: RS 232 C and Midi channels, `Laden` of a missing file, typing a non-PLT name (PRG has "Dies ist keine CAMPUS.PLT Datei !").
