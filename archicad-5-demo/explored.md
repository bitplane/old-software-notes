# ArchiCAD 5.0 PL demo: what has been explored

## Finish stage (29 Dec), newest results: these override older lines below
Screenshots are contact sheets shots/fin-*.png.
- [x] Lamp tool: "Parametry lampy" opened; the pop-up offers only "Szukaj innego typu: Lampa..." (no lamp part in the demo), so none placed (fin-m18).
- [~] Stair tool: "Bieg schodów - Parametry", part "Nic"; "Nowy Bieg schodów..." starts StairMaker 3.0 (Gert Rieger), whose splash hung and ignored a click and Enter. Restarted. Open.
- [x] Settings dialogs read: zone (set Wzn. strefy 0, Wys. 3 and placed), section, roof plane, multi-pitch roof, camera (fin-m18).
- [x] Trim to roof: needs a ROOF PLANE (multi-pitch roof leaves the menu items grey). Walls + plane selected, Zmiany > Polecenia dla ścian i słupów > Wyrównaj ściany/słupy do dachu: walls cut, door and window frames stick out (fin-m27). Ctrl-click way: from Pomoc page 5 only.
- [x] Layers: lock/padlock with Zablokuj; preset "Pokaż i blokuj wszystko" applied (locks shown), then "Pokaż i odblokuj wszystko" (fin-m23, m28).
- [~] Auto-etykiety: dialog read (element ticks, ID / Wewnętrzne ID, 4 positions). Not applied.
- [x] Camera tool: clicks place cameras and a path. Animacja > Pokaż plays in the 3D window and stops on the last view.
- [x] Sun study: Pokaż first says "Rzucanie cieni jest wyłączone." (Włącz rzucanie cieni); then ran, shadows shown (fin-m28).
- [~] Storey filter "Od kondygnacji 0 do 0" with a column on storey 1: column still shown (fin-m29). Ctrl+Y not tried.
- [x] 3D window shows only the selected elements (seen twice: fin-m46).
- [~] PlotMaker: Weź rysunek > DXF (dialog: unit mm/cale, AutoCAD colours or pen numbers, Góra/Przód/Bok) > click on sheet; landed as a speck at top left (10 mm unit).
- [x] Help: Skróty, Składnia GDL (8 pages), About box "5.0 R9 DEMO POL" (fin-m28). 2D/3D Kształty and Skrypt cech not opened.
- [x] Worked example of guide.md followed in a fresh start: walls, door, window, slab, zone A: 41,25 m2, roof, section, 3D, rendering (fin-m46).
- Traps found: a door/window click must be ON THE REFERENCE LINE (tools/house.sh clicks y=500, the outer face); the section tool's layer "elewacje" is hidden in a new project; a section line ends by clicking its last point again (xdotool double-click failed there).

## For the writer
**Explore stages A1 (model, editing) and A2 (2D, dimensions, text, zones, library, sections, GDL) done.**
A colleague did A3 (3D, output, settings, PlotMaker, imports) at the same time: see explored-a3.md.
Sections "A1: ..." and "A2 findings" below hold the detail; the checklists above them are only the index.

Tried, most useful first:
1. A small house: walls (rectangle method + typed x, y), wall settings, door, window, column, slab, multi-pitch roof,
   3D window, storeys, layers. Typed coordinates are relative after the first point; Ctrl+T = current tool's settings.
2. Editing: select, then stretch Ctrl+H, drag Ctrl+D, rotate Ctrl+E, mirror Ctrl+M, copies Ctrl+I/J/K, multiply Ctrl+F,
   split, adjust, fillet/chamfer/intersect, find & select, marquee stretch, Ctrl-click to join a wall.
3. 2D: line (single, chain, rectangle), circle/arc (3 of 4 methods), spline, fill, hotspot.
4. Dimensions (linear, radial, level, elevation, angle), text, label, zone with area (6 x 4 m walls -> 16,98 m2).
5. Objects (only 5 in the demo), section and its window, roof plane, GDL 2D script.
Only from the help (not tried): Shift constraints, Alt locks, user origin, pick-up/inject with Alt, tracing with Space,
wall-to-roof with Ctrl.
Open: lamp and stair tools; zone settings and automatic labels; fixed-width text and editing text; layer dialog locking
and the ready layer combinations; palette hide commands; zoom in/out/pan/full screen; wall/column commands (Polecenia dla
scian i slupow: to roof, split wall); Modyfikuj zaznaczone elementy; redo; cut/copy/paste; snap/show grid; section and
roof-plane settings; disconnecting a section; curve segmentation; rotated rectangle and tangent circle.

Traps: saving, plotting, printing are off (../try.md). Escape does not cancel in the plan (Delete does); in this Wine
setup Escape on an open menu jams the menu bar; the maximised window does not fit. Ctrl+3 does nothing while an element
is half drawn, and then Edit/Options items are greyed too. A tool clicked on empty plan starts an element; the arrow
clicked on empty plan starts a selection rectangle (click twice). A tool whose layer is hidden or deleted opens a
message first (see Dimensions). Dimension text is 1,30 mm by default, unreadable at 1:100 on screen: set 3 mm.
Wall heights in the info box are top and bottom elevations; a slab's "Do kondygnacji 0" is its top.

## Marks and sources
`[x]` tried to completion, `[ ]` open, `[h]` known from the help file only.
English names: "(EN: ...)" are English ArchiCAD 5 names **taken from the help file's own English topic
ids or from general knowledge of ArchiCAD**, not seen in this Polish program. Polish names are exact.
Owners: **A1** screen, units, grid, coordinates, storeys, layers, walls, doors/windows, slabs, roofs,
columns, editing, undo. **A2** 2D tools, dimensions, text, zones, library objects and GDL, sections.
**A3** 3D views, rendering, lists, PlotMaker, imports, settings.
Screenshots are in: `screen.png` (start screen), `menus-2-8.png` (menus Zmiany..Pomoc,
new empty project, greyed state), `tools-hints.png` (info box + status hint for every tool).

## Menus (from the program's resources; greyed state seen on an empty project)

### Plik (File)
- [ ] Nowy Ctrl+N (New) — A3
- [ ] Otwórz... Ctrl+O (Open) — A3
- [ ] Łącz... (Merge) — A3
- [ ] Zamknij Ctrl+W (Close) — A3
- [x] Zachowaj Ctrl+S, Zachowaj jako..., Zachowaj specjalnie ▸ — greyed in the demo (../try.md)
- [x] Otwórz element z biblioteki... (Open library part) — A2 — see A2 findings
- [ ] Otwórz zestawienie cech ▸ (Open property script / listing) — A3
- [ ] Ładuj biblioteki... (Load libraries) — A2
- [ ] Ustawienia digitizera..., Włącz digitizer (Digitizer setup / on) — A3
- [ ] Ustawienia plotera... (Plot setup) — A3
- [x] Kreśl... (Plot) — greyed
- [ ] Układ kartki... (Page setup) — A3
- [x] Drukuj... Ctrl+P (Print) — greyed
- [ ] Otwórz ostatnie dokumenty ▸ (recent documents) — A3
- [ ] Skończ Ctrl+Q (Quit) — A3

### Zmiany (Edit)
- [x] Odwołaj Ctrl+Z (Undo) — A1 — tried
- [ ] Przywołaj Ctrl+Shift+Z (Redo) — A1
- [ ] Wytnij Ctrl+X, Kopiuj Ctrl+C, Wklej Ctrl+V (Cut, Copy, Paste) — A1 (start message: switched off)
- [x] Wymaż (Clear/Delete) — A1 — greyed with nothing selected; the Delete key deletes the selection (tried), the menu item itself not clicked
- [x] Zaznacz wszystko [..] Ctrl+A (Select all; wording follows the tool, e.g. "Zaznacz wszystkie punkty aktywne") — A1 — Ctrl+A tried
- [x] Znajdź i zaznacz (Find & Select) — A1 — see A2 findings
- [ ] Segmentacja krzywych... (Curve segmentation / tracing) — A2
- [ ] Polecenia dla ścian i słupów ▸: Przekształć w ścianę; Wyrównaj ściany/słupy do dachu; Wyrównaj podstawę ścian/słupów do dachu; Podziel ścianę... — A1
- [x] Wykończenia linii ▸: Łuk; Ścięcie; Przecięcie (Fillet, Chamfer, Intersect) — A1 — see A2 findings
- [x] Rozciągnięcie Ctrl+H (Stretch) — A1 — tried
- [x] Podział (Split) — A1 — see A2 findings
- [x] Wyrównanie (Adjust/trim) — A1 — see A2 findings
- [x] Przesunięcie Ctrl+D (Drag) — A1 — see A2 findings
- [x] Obrót Ctrl+E (Rotate) — A1 — see A2 findings
- [x] Odbicie lustrzane Ctrl+M (Mirror) — A1 — tried
- [x] Przesunięcie kopii Ctrl+I, Obrót kopii Ctrl+J, Odbicie lustrzane kopii Ctrl+K (Drag/Rotate/Mirror a copy) — A1 — the three copy commands: Ctrl+I, Ctrl+J tried; mirror copy Ctrl+K open
- [x] Podniesienie... (Elevate) — A1 — see A2 findings
- [x] Powielenie... Ctrl+F (Multiply) — A1 — tried (move)

### Opcje (Options)
- [ ] Czyść przecięcia ścian Ctrl+U (Clean wall intersections; ticked at start) — A1
- [x] Opcje wyświetlania... (Display options) — A1 — see A2 findings
- [ ] Przyklejanie do siatki Ctrl+/ (Snap to grid) — A1
- [ ] Wyświetlanie siatki (Show grid) — A1
- [x] Stan wyjściowy i siatki... (Grids & origin) — A1 — opened, not changed
- [x] Warstwy ▸ Ustawienia warstw...; Pokaż wszystkie warstwy (Layer settings, show all) — A1 — tried: hide all / show all
- [ ] Pióra i kolory... (Pens & colors) — A3
- [x] Rodzaje linii... (Line types) — A2 — see A2 findings
- [x] Rodzaje wypełnienia... (Fill types) — A2 — see A2 findings
- [ ] Materiały... (Materials) — A3
- [x] Struktury warstwowe... (Composite structures) — A1 — see A2 findings
- [x] Kategorie stref... (Zone categories) — A2 — see A2 findings
- [x] Kondygnacje ▸ Ustawienia kondygnacji...; Piętro wyżej; Piętro niżej; Skocz do kondygnacji... (Story settings, up, down, go to) — A1 — tried: insert above, go down
- [ ] Etykiety ▸ Auto-etykiety...; Nadaj etykietę; Usuń etykietę (Automatic labelling) — A2
- [x] Preferencje ▸ Jednostki przy rysowaniu...; Wymiarowanie...; Ruchy myszki...; Obrys stropu i dachu...; Obraz 3D...; Bezpieczeństwo danych...; Różne... (Working units, dimensions, mouse constraints, slab/roof outline, 3D image, data safety, misc.) — A1 units + mouse; A3 the rest — units and mouse pages seen
- [ ] Modyfikuj zaznaczone elementy... (Modify selected) — A1
- [x] Parametry <tool>... Ctrl+T (settings of the current tool; name follows the tool) — each with its tool — Ctrl+T tried for wall, door, window, column, slab, multi-pitch roof

### Obraz (Image) — A3 unless said
- [ ] Parametry widoku 3D... Ctrl+1 (3D projection settings)
- [ ] Wybór składników widoku... (3D: elements to show)
- [ ] Parametry okna widoku 3D... (3D window settings)
- [ ] Parametry przekroju 3D... ; [ ] Przekrój 3D (3D cutaway)
- [ ] Blok; Szkielet; Ukrywanie linii; Kolorowanie (Block, Wireframe, Hidden line, Shaded; Kolorowanie ticked)
- [ ] Ustawienia fotoprezentacji ▸ Efekty...; Wielkość i tło obrazu...; Jaskrawość i częściowa prezentacja...; Pamięć... (PhotoRendering settings)
- [ ] Projekcja fotoprezentacji ▸ (render)
- [ ] Animacja... (Fly-through)
- [ ] Analiza nasłonecznienia... (Sun study)

### Przelicz (Calculate) — A3
- [ ] Ustawienia listy komponentów...; [ ] Lista komponentów (Component list)
- [ ] Ustawienia listy stref...; [ ] Lista stref (Zone list)
- [ ] Ustawienia listy powierzchni...; Lista powierzchni (area list; in the resources, **not in the menu** on an empty plan)

### Wyświetlanie (Display) — A1
- [ ] Przerysuj Ctrl+R (Redraw); [ ] Przebuduj rysunek Ctrl+Y (Rebuild)
- [ ] Odłącz przekrój/elewację (Disconnect section; in section windows) — A2
- [ ] Powiększ Ctrl++; Zmniejsz Ctrl+-; Przemieść Ctrl+' (Zoom in, out, pan)
- [ ] Poprzedni sposób Ctrl+[ (Previous zoom); Stan wyjściowy Ctrl+] (Home); Dopasuj do okna Ctrl+; (Fit in window)
- [ ] Wielkość naturalna (Actual size); Pełny ekran F12 (Full screen)
- [x] Ustal skalę projektu... (Project scale) — see A2 findings

### Okna (Windows)
- [ ] Palety ▸ Kształty palet...; Ukryj wszystkie palety; Ukryj paletę z narzędziami; ...współrzędnych; ...kontrolną; ...info; Ukryj widoki (palette shapes; hide toolbox, coordinates, control box, info box, views) — A1
- [x] Rzut podłogi Ctrl+2 (Floor plan; ticked); [x] Okno 3D Ctrl+3 — tried
- [ ] Lista komponentów; Lista stref; Notatki o projekcie (Project notes); Raport 3D (3D report) — A3

### Tekst (Text) — A2
Greyed until a text window or text block is open.
- [x] items listed under A2 findings, Library part editor; resources (resources: Format...; Znajdź i Zastąp...; Znajdź zaznaczone; Znajdź ponownie; Zastąp ponownie; Skocz do linii...; Komentarz; Usuń komentarz; Sprawdź skrypt)

### Pomoc (Help) — A3
- [ ] Skróty klawiaturowe ArchiCADa... (keyboard shortcuts); Składnia GDL...; 2D Kształty GDL...; 3D Kształty GDL...; Skrypt cech...; ArchiCAD®... (About)

## Toolbox (left palette, two columns; status hint exactly as shown)
| pos | tool (EN) | status hint | info box default | done by |
|---|---|---|---|---|
| 1L | Arrow | Puknij w element albo narysuj zaznaczający prostokąt. | | A1 |
| 1R | Marquee | Wskaż pierwszy punkt obszaru zaznaczania. | | A1 |
| 2L | Wall (ściana) | Wskaż pierwszy punkt ściany. | cegła zwykła, 3,0500 / -0,3500, layer ściany wewnętrzne | A1 |
| 2R | Column (słup) | Wskaż położenie środka słupa. | bloczki betonowe, 2,1000 / -1,0000, ściany zewnętrzne | A1 |
| 3L | Window (okno) | Puknij w ścianę, aby wskazać położenie środka okna. | W BottomHung, 2,4000 / 0,7000 | A1 |
| 3R | Door (drzwi) | Puknij w ścianę, aby wskazać położenie środka drzwi. | D1 Metal, 2,4000 / 0,1000 | A1 |
| 4L | Object (obiekt) | Wskaż położenie obiektu. | Shutter, 0,0000, okiennice | A2 |
| 4R | Lamp (lampa) | Wskaż położenie lampy. | layer lampy | A2 |
| 5L | Slab (strop) | Wskaż pierwszy węzeł stropu. | pustka powietrzna, -0,9000 / -1,0000, podłogi | A1 |
| 5R | Dach wielospadowy (EN: multi-pitch roof; PolyRoof in the help) | Wskaż pierwszy węzeł dachu wielospadowego. | 1,1000 / -2,9000, teren na elewacjach | A1 |
| 6L | Połać dachowa (roof plane) | Wskaż pierwszy węzeł połaci dachowej. | beton lekki, 15,9454°, -0,1500 | A1 |
| 7L | Dimension | Wskaż pierwszy wymiarowany węzeł. | [Arial] 1,30 | A2 |
| 7R | Radial dimension | Puknij w łuk, aby umieścić wymiarowanie biegunowe. | | A2 |
| 8L | Level dimension | Wskaż położenie koty wysokościowej | | A2 |
| 8R | Elevation dimension | Wskaż położenie wymiaru pionowego. | | A2 |
| 9L | Angle dimension | Puknij w pierwszą krawędź lub narysuj pierwszy wektor wymiarowania kątów. | | A2 |
| 9R | Text | Narysuj blok tekstowy stałej szerokości albo puknij podwójnie aby utworzyć blok tekstowy o zmiennej szerokości | [Arial] 2,70 | A2 |
| 10L | Label | Wskaż położenie strzałki etykiety. | | A2 |
| 10R | Zone (strefa) | Wskaż pierwszy węzeł wieloboku strefy. | 1 Mieszkalne i rekreacyjne | A2 |
| 11L | Fill | Wskaż pierwszy węzeł wieloboku wypełnienia. | | A2 |
| 11R | Line | Wskaż pierwszy węzeł linii. | Przerywana | A2 |
| 12L | Circle/arc | Wskaż środek łuku. | Kropkowana gęsto | A2 |
| 12R | Spline (krzywa) | Wskaż pierwszy węzeł krzywej. | Solid Line | A2 |
| 13L | Hotspot | Wskaż położenie punktu aktywnego. | | A2 |
| 14L | Section/elevation | Wskaż pierwszy węzeł linii przekrojowej. | A/1, Dla całego projektu | A2 |
| 14R | Camera | Wskaż położenie kamery. | Ścieżka bez nazwy, 1,7000 / 30,0000 | A3 |
| 15L | (stair object; EN: StairMaker?) | Wskaż położenie obiektu. | 0,0000, okiennice | A2 |

There is **no beam tool** in this version.

## Palettes and screen
- [ ] Toolbar (top row of icons) — A1
- [x] Info box ("Zmiana ustawień...": opens the tool's settings; icon, name, heights, layer, "kondygnacja N") — A1 — see A1 notes below
- [x] Coordinate box (Δx, Δy, Δr, a) — A1 — see A1 notes below
- [x] Control box (snap choice "+", relative construction, tick, parallel, OK, Poniechaj, window button) — A1 — see A1 notes below
- [ ] Bottom-left of plan window: scale 1:100, zoom %, "Widoki...", zoom in, zoom out, pan — A1
- [ ] Mouse: clicks, double-click, shift-click, right button — A1

## Dialogs (titles from the resources)
Animacja; Auto-etykiety; Błąd integralności; Błąd kontroli spójności; Brakujące sterowniki; Dodaj nową linię;
Dodaj nowy widok; Dodanie nowej ścieżki; Drukuj dokument 2D / 3D / listę powierzchni / obrazek;
Format okna tekstowego; Kategorie stref; Kolor; Kondygnacje; Konfiguracja digitizera; Krawędź dachu;
Krawędzie dachu; Kształty palet; Łączenie pięter; Materiały; Miasta; Modyfikacja zaznaczonych elementów;
Opcje uaktualniania elementów bibl.; Opcje wymiarowania; Opcje wyświetlania; Otwórz dokument AutoCADa;
Otwórz element z biblioteki; Parametry dachu / dachu wielospadowego / drzwi / etykiety / fotoprezentacji /
kopuły / krzywej / lampy / linii / listy powierzchni / okna 3D / okna / okotowania poziomów / okręgu-łuku /
płyty-stropu / pofalowanego dachu / połaci dachu / portu szeregowego / przekroju-elewacji / punktów
aktywnych / ściany / ścieżki / słupa / strefy / tekstu / tekstu wymiarowania / węgarków / wymiarowania /
wymiarowania biegunowego / kątów / pionowego; Pióra i kolory; Podniesienie; Powielenie; Powtarzanie;
Preferencje; Przekrój 3D; Rodzaje linii; Rodzaje wypełnienia; Ścięcie/promień łuku; Segmentacja krzywych;
Skala rysunku; Skocz do...; Skocz do kondygnacji...; Słońce; Specjalne ustawienia ukrywania linii;
Środowisko ArchiCAD; Stan wyjściowy i siatki; Struktury warstwowe; Szukanie tekstu; Ustawienia
aksonometrii / digitizera / listy komponentów / listy stref / odwoływania / perspektywy / ruchu kamery /
tekstury; Ustawienie plotera; Utwórz analizę nasłonecznienia; Utwórz scenę RealVR; Warstwy;
Wpisz tekst etykiety; Wybierz przeglądarkę biblioteki; Wybór składników widoku; Wymiarowanie okien/drzwi;
Wzniesienie połaci dachu; Zachowaj ... (greyed commands); Zmiana skali; Zmień wielobok.

## Add-ons (folder Dodatki; .wri readmes in text/readmes.txt) — A3
3DStudio Out, Artlantis Render Out, AutoCAD 2D IO, Camera Out, DWG 3D Out, DXF 3D Out, DateTime GDL,
Lightscape Out, OpenGL Rendering Engine, QuickDraw 3D IO, RealVR Rendering, RenderMan Out, Text GDL IO,
VRML 3D Out, WaveFront 2D In, WaveFront 3D IO, StairMaker.

## PlotMaker (separate program, PlotMaker.exe) — A3
- [ ] menus in text/PlotMaker-dll-menus.txt; dialogs in text/PlotMaker-dll-dialogs.txt

## Findings

### A1: screen, coordinates, units (tried)
- **Screen** (shots/screen.png): menu bar; toolbar row; info box palette ("Zmiana ustawień..." / "Zmiana zaznaczonego..." / "Ostatnio zaznaczone..." when something is selected: icon, name, hatch, two heights, layer, "kondygnacja 0"); toolbox left; coordinate box (Δx Δy, Δr a); control box; plan window with "1:100", "83 %", "Widoki...", zoom in, zoom out, hand (pan). The bottom status bar tells what the program waits for.
- [x] **Coordinates**: after the first click the box shows values relative to that point, starting 0,0000. Typing `x` opens the Δx field (highlighted); `t x`, `10`, `y`, `8`, Enter placed the second point 10 m right, 8 m up. Decimal comma ("0,3") accepted in fields. (`r`, `a` presumably likewise; not tried. The Δ buttons toggle relative/absolute: not tried.)
- [x] **Measuring**: there is no measure command; start a line (or any element) at one point, hover over another and read the box, then press Delete to cancel. Corner to corner of the 10 × 8 house: Δx 10,0000, Δy 8,0000, r 12,8062, a 38,6598° (shots/measure-10x8.png).
- [x] **Units** Opcje > Preferencje > Jednostki przy rysowaniu... : dialog "Preferencje", a pop-up at top picks the page: Jednostki przy rysowaniu, Wymiarowanie, Ruchy myszki, Strop i dach, Obraz 3D, Bezpieczeństwo danych, Różne. Units page: "Jednostka długości" metr (also centymetr; milimetr; stopa i cal ułamkowo / dziesiętnie; stopa dziesiętnie; cal ułamkowo / dziesiętnie), "Ułamki długości" 4, "Jednostka kąta" stopnie dziesiętnie (also stopnie, minuty, sekundy; grad; radian; jednostka mierniczego), "Dokładność kąta" 4, "Dokładność wymiarowania kątów i tekstu" 4. Only metr was used.
- [x] **Mouse constraints** (page "Ruchy myszki", read only): ticks "90° Poziomo — Pionowo", "Stały kąt" 30,0000°, "Kąt odniesienia" 50,1982°; note that the two icons beside (also in the control box: tick and double slash = perpendicular / parallel) set the reference angle while drawing. Active while Shift is held [h].
- [x] **Grid** Opcje > Stan wyjściowy i siatki... (dialog "Stan wyjściowy i siatki", shots/grid-dialog.png): "Przyklejanie do: Siatki modularnej / Siatki przyklejania"; main grid 2,0000 × 1, auxiliary 0 × 0; snap grid 0,0500, offset 0,0000; four fields = the Home view's extents; "Tło", "Linie siatki" colours; "Pokaż". Not changed. [ ] Show grid, snap toggle: not tried (help: holding Esc toggles snap while drawing).
- [h] **Keyboard and mouse** (Pomoc > Skróty klawiaturowe ArchiCADa..., 7 pages, shots/shortcuts-1.png and shortcuts-2-7.png; read them, they are the best summary): click selects; arrow drag a box around nodes; Shift-click adds/removes; user origin: hold Alt+Shift and move cursor to a node (project origin again: hotspot tool, Shift-click the origin, Delete); Alt-X / Alt-Y / Alt-R / Alt-A lock x, y, length, angle, Alt-/ unlock; Alt-click an element picks up its settings, Ctrl+Alt-click gives it the current settings; with a new tool, Space-click an element traces it (slab/roof/fill from walls); Ctrl-click: trim/split walls, place hotspots at intersections, wall to roof; up/down arrow keys change tool, left arrow opens its settings, right arrow switches arrow/last tool; Delete = delete selection / cancel operation; Enter = confirm point; in dialogs Tab, Esc (cancel), Enter (OK).

### A1: building the example house (all tried, 10 × 8 m; shots/3d-house.png, 3d-walls-door-window.png)
- [x] **Wall**: control box has "+" (snap choice), reference-line flyout (wall left of line / axis / right: "Ściana po lewej", "Oś ściany", "Ściana po prawej"), geometry flyout (8 icons: straight, chain, rectangle, rotated rectangle; arc by centre and 3 other curved/curve-following kinds, only icons seen), perpendicular, parallel, OK, Poniechaj. Picked rectangle (status "Wskaż pierwszy narożnik prostokąta ścian."), clicked, typed x 10 y 8 Enter: four walls, 10 × 8 outside.
  A straight wall: click, click (or typed end): "Wskaż pierwszy punkt ściany." then "Określ wielkość ściany."
- [x] **Wall settings** (Ctrl+T with the wall tool; "Parametry ściany", shots/wall-settings.png): three materials (both faces and edge; default "Wapno"), chain icon links them; layer list "Warstwa"; heights: height 3,4000 default, "Do aktywn. stropu", "Do kondygnacji 0" -0,3500, "Do zera projektu"; "Konstrukcja": outline pen 10, fill pen 2, reference line side (3 icons), fill/structure "cegła zwykła", thickness 0,3800, offset 0,0000; ID "Wall-079". Info box shows top and bottom elevation (3,0500 / -0,3500).
- [x] **Change several**: wall tool + Ctrl+A selects all walls, Ctrl+T, set height 3, base 0, thickness 0,3, OK: all four changed.
- [x] **Door** (tool, Ctrl+T "Parametry drzwi"): library part pop-up (default "D1 Metal"), preview with flip/next buttons, material "Sosna malo...", cut style radios, "Pióra symbolu" pen 3, width 0,6, opening height 2,4, head height 2,5 (follows), sill 0,1; "Wymiary" and "Węgarek" (reveal, 0,21) with "Ustaw..."; "Odbicie"; parameter list (frame thickness etc.); ID "Door-029". Set 0,9 / 2 / 0. Placing: click on the wall ("Puknij w ścianę, aby wskazać położenie środka drzwi."), then click a side ("Puknij w jedną z dwóch orientacji pojawiania się drzwi.").
- [x] **Window** ("Parametry okna"): default "W BottomHung", width 0,9, height 2,4, head 3,1, sill 0,7, reveal 0,05, ID "Wind-067". Set 1,5 / 1,2 / 0,9 (head became 1,9). Same two clicks.
- [x] **Column** ("Parametry słupa"): material, core 0,38 × 0,38, pens 10 and 2, veneer ("Wykończenie") 0,05, height 3,1, "Do kondygnacji 0" -1, two "Połączenie ze ścianą" icons, layer ściany zewnętrzne. One click places it (defaults used).
- [x] **Slab** ("Parametry płyty/stropu"): three materials "Ceramika+", pen 2, structure "pustka powietrzna", thickness 0,1, "Do kondygnacji 0" -0,9 (this is the **top** of the slab), "Pokaż zarys na: Wszystkich piętrach / Piętrze wyżej / Piętrze niżej", layer podłogi. Geometry flyout: polygon, rectangle, rotated rectangle (shots/slab-geometry-flyout.png). Set 0,3 / top 0, rectangle, clicked two outer corners.
- [x] **Multi-pitch roof** ("Parametry dachu wielospadowego"): "Liczba poziomów" 2, level heights 1,0 / 3,0 / 0,0, materials "Trawnik" and "Sosna malo...", pen 51, "Do kondygnacji 0" -2,9 (set 3), same three outline checkboxes, ID "HRoof-17". Rectangle method, two corners: a mansard-like hip roof, info box 7,0000 / 3,0000.
- [ ] **Roof plane** (Połać dachowa; "Parametry połaci dachu"; default 15,9454°, beton lekki): not tried.
- [x] **3D window** Ctrl+3 (Okna > Okno 3D), back Ctrl+2. Shows the house shaded in perspective/axonometry at once; windows, door, slab edge and roof correct. Ctrl+3 is ignored while an element is half-drawn (cancel with Delete first).

### A1: editing (tried)
- [x] **Undo** Ctrl+Z removed the last operation (wall; rotated copy); Redo then lights up.
- [x] **Select** with the arrow: click on a node of the element (black dots appear). Ctrl+A with a tool active selects all of that kind.
- [x] **Drag a copy** Ctrl+I: "Wskaż punkt odniesienia przy przesuwaniu.", click a point, type x 2 Enter: a copy 2 m to the right; the original stays selected.
- [x] **Rotate a copy** Ctrl+J: click centre, click start direction, click end direction.
- [x] **Mirror** Ctrl+M: "Wskaż punkt początkowy osi odbicia lustrzanego.", two clicks give the axis; the column moved across it (not copied).

### A1: storeys and layers (tried)
- [x] **Storeys** Opcje > Kondygnacje ▸ Ustawienia kondygnacji... — dialog "Kondygnacje" (shots/storeys-dialog.png): columns Nr, Nazwa, Wzniesienie (elevation), Wysokość (height; default storey 0: 0,0000 / 3,5000); "Wstaw wyżej", "Wstaw poniżej", "Usuń piętro", "Kopiuj z piętra", "Wymaż z piętra", "Wklej na piętro", "Wytnij z piętra", "Kontrola wklejania" (a tick box per element kind), "Lista poleceń" (queued actions, e.g. "Wstaw wyżej0", done on OK). Wstaw wyżej + OK made storey 1 (3,5000, height 3,7000) and switched to it (empty plan, info box "kondygnacja 1").
- [x] Opcje > Kondygnacje > Piętro niżej (third item): back to "kondygnacja 0".
- [ ] Skocz do kondygnacji..., Piętro wyżej, copy/paste between storeys (Kopiuj z piętra may be blocked like Kopiuj: try), ghost/trace of other storeys: open.
- [x] **Layers** Opcje > Warstwy ▸ Ustawienia warstw... — dialog "Warstwy..." (shots/layers-dialog.png): "Parametry warstw": Nowa..., Zmień nazwę..., Wymaż; list with a lock and an eye icon per layer; Zablokuj, Odblokuj, Zaz. wszystko, Pokaż, Ukryj; "Wypisz wg: Nazwy / Rozszerzenia / Tego rozszerzenia: EXT". "Kombinacje warstw": Dodaj, Modyfikuj, Wymaż; e.g. 3D+Teren, 3D+Teren+ wszystkie meble, Dokumentacja do druku, Elektryka, Pokaż i blokuj wszystko, Pokaż i odblokuj wszystko. "Zaz. wszystko" + "Ukryj" + OK emptied the plan; Warstwy > Pokaż wszystkie warstwy brought it back.
  Each element kind has its own default layer (see the toolbox table); the multi-pitch roof defaults to "teren na elewacjach".
- [ ] New/rename/delete layer, lock, combinations: open.

### A1: editing walls (tried; shots/wall-ctrl-click-join.png, multiply-*.png)
- [x] **Extend/trim a wall to another**: select wall B with the arrow, pick the wall tool, **Ctrl-click the other wall's reference line**: B was extended up to it with a clean T joint.
- [x] **Stretch** Ctrl+H: select, Ctrl+H ("Wskaż punkt odniesienia przy rozciąganiu."), click the end node, click the new place: the wall got longer.
- [x] **Multiply** Ctrl+F: dialog "Powielenie": Przesunięcie / Obrót / Podniesienie; "Liczba kopii" (1); "Przesunięcie w pionie" (0,0000); Skokowo (step) / Rozłożenie (spread). After OK give a reference point and the end point (typed y 2 Enter): copies every 2 m. I typed 3 into the count after a double click and got 2 copies: check the count field.
- [x] **Delete key** removes the selection; a wall that had been joined to the deleted one keeps its open end. The menu then reads "Odwołaj Usuń / 0. Kondygnacja" (Undo names the action and storey).
- [x] Elevate (greyed with no selection), Drag Ctrl+D, Rotate Ctrl+E (their copy forms work), Podział, Wyrównanie, Łuk/Ścięcie/Przecięcie, Polecenia dla ścian i słupów, Znajdź i zaznacz, Modyfikuj zaznaczone elementy, marquee tool, Shift-click selection. — see A2 findings
- [ ] Cut / Copy / Paste: the start message says cutting and pasting are switched off; "Wklej" is nevertheless not greyed on a new project. Not clicked.
- [ ] Also open in A1: Czyść przecięcia ścian, Opcje wyświetlania, Struktury warstwowe, Przyklejanie/Wyświetlanie siatki, Display (zoom) commands, Palety submenu, toolbar icons, Widoki, scale box.

## A2 findings (second explore agent): 2D, editing, dimensions, text, zones, library, sections

### Line tool and line editing (all tried)
- [x] **Line** (tool 11R): "Wskaż pierwszy węzeł linii." → "Określ wielkość linii."; typed x, y work. Control box: "+", arrowhead flyout (none / start / end / both), geometry flyout: single, chain ("Wskaż pierwszy węzeł łamanej.", double-click ends), rectangle ("Wskaż pierwszy narożnik prostokąta." → "Określ wielkość prostokąta składającego się z linii."; typed x 4 y 2 gave 4 × 2 m), rotated rectangle (icon only). Ctrl+T "Parametry linii": line type pop-up (default "Przerywana"), arrowhead 4 buttons, arrow size in mm, pen 1 line, pen 2 arrow, arrow-shape button, "Warstwa" list (default "elem. na przekrojach"), OK / Poniechaj; Escape cancels the dialog.
- [x] **Drag** Ctrl+D (menu "Przesunięcie"): select, Ctrl+D, "Wskaż punkt odniesienia przy przesuwaniu.", click, "Wskaż punkt końcowy przesuwania.", click. Moved.
- [x] **Rotate** Ctrl+E ("Obrót"): "Wskaż centralny punkt obrotu." → "Wskaż punkt początkowy łuku obrotu." → "Zakończ operację obracania." Turned a line 90°.
- [x] **Mirror a copy** Ctrl+K: "Wskaż punkt początkowy osi odbicia lustrzanego." → "Skończ rysowanie osi odbicia lustrzanego."
- [x] **Split** (Zmiany > Podział): select, command, "Puknij w łuk/krawędź lub narysuj linię podziału zaznaczonych elementów." (click, "Zakończ linię podziału", click) → "Puknij po wybranej stronie linii podziału, aby wybrać która część elementów pozostanie zaznaczona." Two crossing lines were each cut in two.
- [x] **Adjust** (Zmiany > Wyrównanie): select, command, "Puknij w łuk/krawędź lub narysuj linię wyrównania zaznaczonych elementów." (two clicks; second prompt "Zakończ linię wyrównania."): the line was trimmed to it. Undo reads "Odwołaj Wyrównanie zaznaczonego / 0. Kondygnacja".
- [x] **Fillet** (Zmiany > Wykończenia linii > Łuk): select two lines, dialog "Ścięcie/promień łuku" with one field (0,5000), OK: ends joined with an arc.
- [x] **Intersect** (... > Przecięcie): select two lines, no dialog: both extended to meet in a corner.
- [x] **Shift-click** with the arrow adds a second element to the selection; info box heading "Ostatnio zaznaczone...".

### Circle / arc tool (12L) (tried)
Geometry flyout, 4 methods:
1. [x] centre: "Wskaż środek łuku." → point on the arc (click, or type r + Enter) → "Określ wielkość łuku/okręgu." → end point (same angle as the start = full circle).
2. [x] three points: "Wskaż pierwszy punkt leżący na łuku." → "Wskaż drugi węzeł budujący łuk oparty na 3 punktach." → "Wskaż trzeci węzeł budujący łuk oparty na 3 punktach." → "Określ wielkość łuku/okręgu."
3. [ ] tangent: "Wskaż punkt leżący na łuku lub krawędź styczną do łuku." → "Wskaż punkt okręgu lub krawędź styczności." (twice) → "Puknij, aby wskazać pozycję okręgu." My three arbitrary points made no circle.
4. [x] series of tangent arcs: "Wskaż pierwszy węzeł serii łuków." → "Wskaż kierunek styczny do pierwszego łuku." → "Wskaż następny punkt serii łuków." ..., double-click ends: a smooth S of arcs.
Info box default line type "Kropkowana gęsto", layer "Warstwa ArchiCADa".

### Edit commands, continued (tried)
- [x] **Chamfer** (Zmiany > Wykończenia linii > Ścięcie): same dialog "Ścięcie/promień łuku" (0,5000); cuts every corner between the selected lines with a straight piece. Undo reads "Zetnij narożnik".
- [x] **Marquee** (tool 1R): "Wskaż pierwszy punkt obszaru zaznaczania." → "Określ wielkość zaznaczanego obszaru."; then Ctrl+D asks "Wskaż punkt końcowy rozciągania." (dragging a marquee = stretching what is in it). Delete removes the marquee. Control box shows two extra flyouts for it (not opened).
- [x] **Find & select** (Zmiany > Znajdź i zaznacz): floating palette "Znajdź i zastąp" (not closed by Escape; X closes). Tick boxes: element type (icon pop-up with every tool), fill, pen, line type, material, layer ("Warstwy..."), "Wzniesienie" (jest równe..., "Do kondygnacji 0" / "Do zera projektu"), "Nazwa" (zawiera, "Nazwy..."), "ID", "Czcionka"; counter "Zaznaczono:N"; buttons "Dodaj do zaznaczenia", "Usuń z zaznaczenia". Chose line + Add: "Zaznaczono:17".

### Fills, splines, hotspots, resources
- [x] **Fill** (11L): "Wskaż pierwszy węzeł wieloboku wypełnienia." → "Wskaż kolejny róg wieloboku wypełnienia."; click the first node to close. Default pattern "pustka powietrzna", red outline. Ctrl+T "Parametry wypełnienia": "Orientacja:" Kierunek oryginalny / Kierunek wskazany; pens 10 (outline) and 91; "Pokaż powierzchnię" (show area, not ticked by me); pattern picture; "Warstwa"; ID "Fill-082".
- [x] **Spline** (12R): "Wskaż pierwszy węzeł krzywej."; click nodes, double-click ends: smooth curve through them.
- [x] **Hotspot** (13L): "Wskaż położenie punktu aktywnego."; one click, a small x.
- [x] **Fill types** (Opcje > Rodzaje wypełnienia...): "Zmień wybrany typ:" Wzorek punktowy, Wzorek wektorowy, Odstęp, Kąt, Skalowane z rzutem / Skal. niezależnie, Przykład; "Typy:" list with Powiel..., Zmień nazwę..., Wymaż; "Dostępne dla:" tick boxes. Not changed.
- [x] **Line types** (Opcje > Rodzaje linii...): Nowa..., Zmień nazwę..., Wymaż; "Zmiany wybranego typ:" Kreska / Przerwa values (Przerywana 1,411 / 0,705), Skaluj z rysunkiem / Skaluj niezależnie. Not changed.
- [x] **Composite structures** (Opcje > Struktury warstwowe...): "Warstwy wybranego typu" with "Rdzeń" ticks (example: bloczki betonowe, izolacja twarda, gips), "Całkowita grubość" 0,3100, Dodaj, Wstaw, Wymaż; layer thickness and two pens; "Typy:" (bloczki betono 25 cm, tynk; bloczki betonowe 20 cm; cegła licówka/...; cegła zwykła 11.5 / 24 / 36.5 cm ...) Powiel..., Zmień nazwę..., Wymaż. Not changed.
- [x] **Zone categories** (Opcje > Kategorie stref...): codes/names "0 BGF CAŁKOWITA POWIERZCHNIA", "1 HNF Mieszkalne i rekreacyjne", "2 Biuro", "3 Produkcja i badania", "4 Magazyny i sprzedaż", "5 Edukacja i kultura"…; Nowa..., Wymaż; Kod, Nazwa, Kolor; stamp "Zone Stamp" with defaults Nazwa strefy = ROOM NAME, Numer strefy = ROOM NUMBER, Rozmiar liter [mm] = 2,0000. The stamp itself is in English.
- [x] **Display options** (Opcje > Opcje wyświetlania...): Czyść przecięcia ścian (Tak), Linie osi dachu (Ukryj), Uchwyty wypełnień (Pokaż), Tekst (Tekst), Uchwyty rysunku (Pokaż), Głębokość przekroju (Pokaż); under "Opcje wyświetlania, drukowania i kreślenia:" Grubość linii (Prawdziwa grubość), Wypełnienia ścian (Wzorek wektorowy), Wypełnienia wieloboków (Wzorek wektorowy), Drzwi i okna (Pokaż na rzucie), Wieloboki stref (Pod wypełnieniami). Read, not changed. Greyed while an element is half drawn.

### Dimensions (tried)
- [x] **Linear** (7L): "Wskaż pierwszy wymiarowany węzeł." → "Wskaż kolejny punkt wymiarowania." (as many as wanted) → double-click → "Wskaż pozycję linii wymiarującej." → click. Default text [Arial] 1,30 mm: unreadable at 83 %.
- [x] **Radial** (7R): "Puknij w łuk, aby umieścić wymiarowanie biegunowe.": one click on the circle gave "R 2,00" (circle drawn with r = 2). Settings "Parametry wymiarowania biegunowego": Liczby (font, size, Kursywa, number above/in/below), Typ (2), Etykieta (3 directions), Przedrostek "R", Opcje..., pens 7/2/1, Warstwa.
- [x] **Level** (8L): "Wskaż położenie koty wysokościowej": one click on the plan gave "±0,00".
- [x] **Elevation dimension** (8R): "Wskaż położenie wymiaru pionowego.": one click on the plan gave "13,78" (the point's y; meant for sections).
- [x] **Angle** (9L): "Puknij w pierwszą krawędź lub narysuj pierwszy wektor wymiarowania kątów." → "Wskaż drugą krawędź lub narysuj drugi wektor." → "Wskaż położenie wymiarowania kąta.": two wall edges gave "90,00°". Settings "Parametry wymiarowania kątów": Liczby, Typ (2), Linie pomocnicze (4), 3 text directions, Opcje...
- **Trap: layer messages.** Choosing a tool whose stored layer is missing or hidden opens "Zmiany...": "Poprzednia warstwa tego narzędzia została usunięta. Proszę wybrać inną warstwę." (Poniechaj / Wybierz warstwę, which opens the tool's settings with OK greyed until a layer is picked) or "Warstwa 'elewacje' jest ukryta. Pokaż ją lub wybierz inną warstwę dla tego narzędzia." (Pokaż warstwę / Poniechaj / Wybierz warstwę).

### Zoom, palettes, scale, layers (tried unless marked)
- Menu **Wyświetlanie**: Przerysuj Ctrl+R, Przebuduj rysunek/model Ctrl+Y, Odłącz przekrój/elewację, Powiększ Ctrl++, Zmniejsz Ctrl+-, Przemieść Ctrl+', Poprzedni sposób Ctrl+[, Stan wyjściowy Ctrl+], Dopasuj do okna Ctrl+;, Wielkość naturalna, Pełny ekran F12, Ustal skalę projektu...
- [x] **Fit** (Dopasuj do okna): 83 % → 112 %. [x] **Poprzedni sposób**: back to 83 %. [ ] zoom in/out/pan, natural size, full screen.
- [x] **Project scale** (Ustal skalę projektu...): dialog "Skala rysunku", pop-up 1:100 and field "1:" 100, OK / Poniechaj. Not changed.
- **Okna > Palety**: Kształty palet..., Ukryj wszystkie palety, Ukryj paletę z narzędziami, Ukryj paletę współrzędnych, Ukryj paletę kontrolną, Ukryj paletę info, Ukryj widoki. [ ] none clicked.
- **Opcje > Warstwy**: Ustawienia warstw... Ctrl+L, Pokaż wszystkie warstwy, and ready layer combinations: 3D+Teren, 3D+Teren+ wszystkie meble, Dokumentacja do druku, Elektryka, Pokaż i blokuj wszystko, Pokaż i odblokuj wszystko, Pokaż wszystko, blokuj 3D, Tylko elementy 2D, Tylko elementy 3D, Tylko ściany. [ ] no combination applied by me; layer dialog not opened by me (A1 used it); locking open.
- **Okna** menu after a section exists also has "Przekroje/elewacje ▸".

### Text, label, zone (tried)
- [x] **Text** (9R): "Narysuj blok tekstowy stałej szerokości albo puknij podwójnie aby utworzyć blok tekstowy o zmiennej szerokości"; double-click, "Wpisz tekst.", type, click outside to finish. "Testowy napis 123" placed. [ ] fixed-width block, editing existing text, the Tekst menu.
- Settings "Parametry tekstu": font [Arial], Zwykły, Kursywa, Gruby, Podkreślony, 3 alignments, "Odstęp wierszy" Pojedynczy / 1 1/2 / Podwójny / Inny, pen 12, size 2,7000 mm, "Pochylenie bloku tekstowego" 0,0000 (rotation), "Punkt kotwiczny" (9 points), Warstwa.
- [x] **Label** (10L): "Wskaż położenie strzałki etykiety." → "Wprowadź następny punkt kotwiczny linii poziomej odnośnika." → "Wprowadź następny punkt kotwiczny linii wskazującej odnośnika." → dialog "Wpisz tekst etykiety", OK: red leader with arrow and the text.
- [x] **Zone** (10R): "Wskaż pierwszy węzeł wieloboku strefy." → "Wskaż następny punkt wieloboku strefy.", click the first node to close: the stamp appears by itself, "Central Heating Room / <floor type> / A: 16,98 m2" (English defaults). Area check: walls 6 × 4 outside, 0,38 thick → inside 5,24 × 3,24 = 16,98.
- [ ] Zone settings dialog, zone list (colleague), automatic labelling (Opcje > Etykiety: Auto-etykiety..., Nadaj etykietę, Usuń etykietę).

### Library objects (tried)
- [x] **Object** (4L) settings "Obiekt - Parametry": library part pop-up, material, "Pióra symbolu", width, depth, angle, "Odbicie", "Do kondygnacji 0" / "Do zera projektu", "Pokaż na:" Wszystkich piętrach / Piętrze wyżej / Piętrze niżej, Warstwa, ID "Obj.-083", "Parametry" list. "Wskaż położenie obiektu.": one click places.
- The demo's object library holds only: Shutter, stair 9, Tree, Tree Tr-Big, Tree Tr-Small (heading "10700 Exterior Sun Controls"), plus "Szukaj innego typu: Obiekt..." and a greyed "Wybierz przeglądarkę...". Placed "Tree Tr-Big" 3,5241 × 3,5433, Wysokość 8,5344.
- [ ] Lamp (4R), stair tool (15L), Ładuj biblioteki.

### Sections / elevations, details (tried)
- [x] **Section/elevation** (14L): "Wskaż pierwszy węzeł linii przekrojowej." → "Wprowadź następny punkt wyznaczający linię przekrojową." (double-click ends) → "Wskaż płaszczyznę, rzutowania elewacji, oraz opcjonalnie zasięg obserwacji.": click the side to look to. Markers "A/1" appear; the next one is A/2. Info box: "Dla całego projektu".
- [x] **Section window**: Okna > Przekroje/elewacje > "A/1 / Model": walls cut and hatched at 174 %. There Wyświetlanie > "Odłącz przekrój/elewację" is enabled and Ctrl+Y reads "Przebuduj model". [ ] disconnecting, section settings.
- **Details**: I found no detail tool in the toolbox.

### Roof plane, elevate (tried)
- [x] **Roof plane** (6L): "Wskaż pierwszy węzeł połaci dachowej." → "Narysuj oś odniesienia połaci dachu." (two clicks) → "Puknij, aby wskazać kierunek wzniesienia połaci dachu." → "Wskaż pierwszy róg połaci dachu." → polygon, click first node to close: an outline on the plan. Defaults: beton lekki, 15,9454°, -0,1500, layer "teren na elewacjach". Not checked in 3D. [ ] its settings dialog.
- [x] **Elevate** (Zmiany > Podniesienie...): dialog "Podniesienie", "Wznieś zaznaczone o:" 0,0000, OK / Poniechaj (opened, cancelled).

### Library part editor (GDL)
- With objects selected, Plik > Otwórz element z biblioteki... says "Zaznaczono 2 elementów bibliotecznych." (Poniechaj / Otwórz wszystkie). (Zone stamp counts as one.)
- Part window (title = part name): "Typ: Obiekt", buttons "Wymiar symbolu 2D", "Postać 3D -> Symbol" (greyed), "Sprawdź skrypt GDL", "Uaktywnij okno ▸", "Fragmenty symbolu 2D ▸", ticks "Pokaż osie współrzędnych w 3D", "Aktywne punkty"; "Zmienna: Nowa / Usuń"; table Zmienna / Typ / Nazwa / Wartość (tree: A "Wymiar X" 3,5241, B "Wymiar Y" 3,5433, C "Wysokość" 8,5344). Script windows are titled e.g. ".../ Skrypt 3D". While they are active most plan commands are greyed.
- [x] **A 2D script of ours**: Uaktywnij okno lists Symbol 2D, Skrypt 2D, Pełny widok 2D, Skrypt 3D, Widok 3D, Skrypt cech, Komentarz, Obrazek podglądu. In "Tree Tr-Big / Skrypt 2D" (empty) typed `CIRCLE2 0, 0, 1` / `LINE2 -1, -1, 1, 1` / `RECT2 -1, -1, 1, 1`; Ctrl+= (Tekst > Sprawdź skrypt) answered "Skrypt GDL jest poprawny." (title "Ostrzeżenie!"); Pełny widok 2D ("Tree Tr-Big / Pełne 2D", 403 %) drew circle, square and diagonal. Not saved; 3D script not edited.
- [x] Menu **Tekst** (active in a script window): Format..., Znajdź i Zastąp... Ctrl+F, Znajdź zaznaczone Ctrl+H, Znajdź ponownie Ctrl+G, Zastąp ponownie Ctrl+T, Skocz do linii... Ctrl+L, Komentarz Ctrl+M, Usuń komentarz Ctrl+U, Sprawdź skrypt Ctrl+=. Only Sprawdź skrypt tried.

### A2 screenshots (in shots/; each panel is labelled with its step name)
a2-lines-arcs-fill.png; a2-edit-move-split.png (e0 before and p0 after drag, rotate, mirror copy; p1-p2 split; p3 adjust);
a2-edit-fillet-find.png (fillet, intersect, chamfer, find palette); a2-resources.png (line, fill, fill types, line types,
display options, composites, zone categories, object and text settings); a2-dimensions.png; a2-text-label-zone.png;
a2-section-roof.png; a2-library-gdl.png.
