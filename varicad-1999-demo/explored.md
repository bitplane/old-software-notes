# VariCAD Demo 7.0-1.6 (1999): explored checklist

## For the writer
**Tried to completion** (details in sections 0, 0b and "Third pass, part 2"): lines, rectangle, polygon, arrows, graph,
axes, circles, arcs (osr/osb/o3b/o2b/2er), points (bod/bup/buv), tangent circles, **tangent lines (tan)**, spline,
ellipse, **multiline (nca), shaft (hri)**, move, rotate, scale, **mirror**, array, offset, stretch, trim, extend, split,
cut segment, corner, chamfer, fillet, arc-to-circle, erase, undo, **explode**, **hide/unhide**, **move to current layer
(mvr)**, distance, item info (`pol`), text (tex, poz, etx, **atx**), dimensions (horizontal, **vertical**, oblique,
diameter, radius, angle, chain, baseline, diameter/thread prefixed; **rewrite ekt, move text pkt**), surface mark, weld
mark, **tolerance frame**, hatching (sra, asr), frame, **blocks (ibl, eda, eab), insert a .bkb/.dxf block (vbl),
library part (bolt), title block insert and fill-in (zin), symbol insert (vls), construction lines (vkv, skv, mvk)**,
settings dialogs (tpr, kpr, spr, ces, for, zvu; read, not changed).
**Refused:** save drawing and save block ("demo nepíše na disk" for the block); `!razkus` ("makro nelze spustit").
**Started, not finished:** `otv` holes (second point never accepted; see Finish pass), 
`ptx`, `stx`, `ztx`, `vsy` (stops at the symbol-number prompt), `pmn`/`kmn` sets (menus seen), angle query `uhe`.
**Open** (never run): obt result, dbo result check, dhr, bkr, dpo/dro/dzv/dpr, sit, the other construction-line variants,
kvr/kvz/skz/skr/hrz/vrz/srz and vertical/oblique D and thread dimensions, ebl/erb/ili/isy, vmn/smn, rbf, pre, esp, vlt,
eko, macros, parts list (exa, tas, gzi), calculators, chp, sou, vrs, ucs, saved views, printing (colleague's part).
**Most useful for a reader of the guide:** the demo cannot save, but `vbl` brings a DXF into a drawing, and the converter
(how-to.md) makes .dwb from DXF.

**Traps**
1. Under Wine here only one prompt line showed until the window was resized (xdotool windowsize, then move to 0,0);
   with one line, number entry cannot be seen. Not an issue on a real 1999 screen.
2. No Save: "Demo verze - nezapisuje editované soubory na disk"; quitting does not ask.
3. Esc leaves the command and **throws away what is unconfirmed**. Confirm with Enter or the right button.
4. **Order differs from most CAD**: transforms ask for the points and numbers first and the items last
   (move: from, to, number of copies, then select). Number of copies 0 = move the original.
5. A left click on empty space while selecting starts a selection window (two corners), so a missed pick looks like
   a hang: "definuj výřez zadej druhý roh". A failed single pick says "položka nenalezena" and the next click is eaten.
6. Picking with the default 8 px aperture often missed; command `ape`, size 14, cured it here.
7. Typed coordinates: at a point prompt `k`, then `x,y` + Enter; the mode stays (type the next `x,y` directly, no
   `k`); while in it the mouse is ignored and the right button does not confirm. The prompt says F3 ends it; F3 sent
   by xdotool did nothing, so typed polylines could not be stored here (Esc drops them). Not checked on a real keyboard.
8. Ctrl+a is "union solids" (spt), not "select all": pressed in a 2D dialog field it left the drawing area black
   until the program was restarted (seen once).
9. Typed coordinates are `x,y` with a comma; values in prompts and dimensions use a decimal comma.
10. Drawing commands switch layer by themselves (dimension -> kota, hatching -> srafy, axes -> osa).
11. Converter: converts all listed files; reads DXF text as cp852 (cp1250 accents are lost).
12. The Open dialog's name field takes no path.
13. `vbl` (and `zin`): click one of the "Definované cesty" buttons and then a file in the list; a typed name is looked
    for as .bkb.
14. After a command ends, Enter at the empty prompt repeats it: an extra Enter reopens dialogs.
15. Placing a block, library part, title block or symbol: click (preview), then Enter.

**Input keys at a point prompt** (help "Grafický vstup polohy"; the program itself prints "Snap mody : L M A @ O X F P Z
S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez, +/- zapíná/vypíná dynamický navigátor"): L line end, M midpoint,
A arc end, @ arc/circle centre, O nearest on item, X intersection, F intersection of two picked items, P point,
Z reference point of block, S constraint point, G from segment end by distance, K absolute x,y (tried), D dx,dy,
R polar, B from last point at angle to an item, # perpendicular, T tangent, E between two points, space = nearest grid
point, I cursor position, C construction-line intersection, Q set origin at cursor, W enter origin, 1-4 circle
quadrants 0/90/180/270; + / - dynamic navigator on/off. Angle input (help): L R D U take a segment's direction.

### Finish pass (stage "finish")
- `mpe` / `mst` **work**: the popup opens first; click a numbered button inside it (earlier clicks had missed the
  window), THEN pick items and confirm. Prompt then: "vyber položku k modifikaci do čísla barvy 2". 
- `otv`: the dialog's diameter (průměr) and count (počet) fields start EMPTY; with 10 and 6 filled in, circle mode asks
  "zadej střed kruhu", then "zadej střed prvního otvoru"; a click there left the prompt unchanged, right button/Enter
  ended the command, nothing drawn. Typed points did not advance "zadej střed kruhu". Open: from help only.
- `ztx`: popup doleva / doprostřed / doprava / Zpět / Ven (ESC) seen again; justify not completed. `stx`, `ptx` move,
  and use of sets (`vmn`, `smn`) not completed: the guide takes them from the manual (lib\help\man.cz).
- Sibling versions (installers unpacked, not run; `lib\commands.cz` compared): 1997 has 354 commands, 1998 391,
  1999 435. In 1999 and not 1998 (main ones): otv, stat, roz-family... 3D br3 bv3 rov zpx zrc3 zve3, igsi/igso, inz/
  kos*. In 1998/1997 and gone in 1999: e32n epa kpa rkk rkr rrh rro rrr tpa (+ edi ptv2 in 1997).

## 0. The 2D commands, one by one (second explore pass)
Prompts are copied from the screen (long ones are cut at "…"; full text of each command is in `txt/man.txt`, the
manual). "click" = left button; "confirm" = Enter or right button. Point prompts add the two lines
"Snap mody : L M A @ O X F P Z S G 1 2 3 4 5 6 / K D R B # T E I C Q W mez, +/- zapíná/vypíná dynamický navigátor";
item prompts add "Select-mody pro jednoduché výběry : L A mez +/- adv. mode" (letters vary). Most commands repeat
until Esc. Command names are typed at "vyber položku z menu nebo zadej příkaz :".

### Drawing (shots/20-22)
- `car` Volný vstup, line: "bod lomené čáry (F4 další volba)"; click points, confirm. F4 options (help): close,
  orthogonal, freehand, whole polyline or separate segments; 128 segments per item.
- `obd` Obdélník, rectangle: "zadej první roh obdélníku", two corners. Result seen: 40 x 20 etc. as clicked.
- `mno` Mnohoúhelník, polygon: dialog "definuj kreslení mnohoúhelníku": počet vrcholů (vertices), poloměr kružnice
  (radius), určující kružnice je: vepsaná (inscribed) / opsaná (circumscribed); natočení: určí se kurzorem (by cursor) /
  na hraně (on an edge) / na vrcholu (on a vertex); OK. Then "zadej polohu středu polygonu (F4 další volby)": one click
  draws one. 5 vertices, radius 25 gave a pentagon about 59 mm wide (so 25 was the inscribed radius).
- `sip` Šipky, arrow: "bod lomené čáry tvořící šipku (F4 další volba, F3 parametry š…)"; points, confirm. Drawn in
  white with the head at the last point.
- `gra` Graf: "zadej název souboru hodnot grafu :"; a text file in the working folder with "x y" lines
  (`20 40` / `60 60` / ...) drew one polyline through them at once.
- `osy` Osy, axes: popup Lineární / Kružnic / Zpět / Ven (ESC). Lineární: "první bod", "druhý bod" -> dash-dot white
  line on layer osa, a few mm past both points. Kružnic: "vyber kružnici" -> two crossing axes about 5 mm past the circle.
- `tan` Tangenty: "vyber první kružnici k tvorbě tečny", "vyber druhou kružnici…". Tried with the small aperture, one
  pick always failed; **no tangent drawn**.
- `nca` Násobná čára, multiline: dialog poloměr zaoblování 25 (rounding radius), vzdálenost 1./2. čáry od středu 8 / 10
  (offsets), options 1/2 opakování (1 or 2 copies each side), zaoblovat hrany, středová čára (centre line), s přesahem,
  definice vrstvy střed. čáry, zamykání čáry (closed), button změna vrstvy střed. čáry. Nothing was drawn (my OK click
  probably missed).
- `hri` Hřídele, shaft: dialog poloměr zaoblení, sražení hrany (chamfer); odečet dx od X souřadnice zadané: jako první /
  jako poslední; zaoblovat přechody, nesrážet hrany, srazit hrany vždy / jen na začátku a konci / jen v následujícím
  bodu; následuje konstantní průměr / kužel. Then "ukaž posici - výchozí bod". Not drawn.
- `eli` Elipsa: "zadej střed elipsy (F4 kružnice pro změnu na elipsu)", "zadej orientaci velké poloosy", "délka velké
  poloosy (F4 z klávesnice) :", "délka malé poloosy (F4 interaktivně, F3 úhel pohledu na kr.)", "startovní uhel
  elipsy", "koncový uhel elipsy". All by clicks; same start and end angle = full ellipse. Numbers typed without F4
  are ignored.
- `spl` Spline: popup Prochází body (through points) / Vyhlazuje nerovnosti (smoothing); "ukaž body tvořící spline
  (min. 4, max. 64), Enter konec"; confirm; "zadej počet segmentů (F4 křivka bude uzavřená) [32]"; Enter draws.
- `bod` point: "poloha bodu", one click; shown as a small diamond.
- `bup` points by count: "zadej první bod úsečky", "…druhý…", "zadej počet (F4 pro inter. zadání přibližné vzd.) [3]".
  4 over 60 mm = points every 20 mm including both ends.
- `buv` points by distance: two points, "zadej vzdálenost (F4 interaktivně) :". 25 over 60 mm: at 0, 25, 50.
- `bkr` points on circle: not run (help: centre, rim point, two angle limits, count).

### Circles and arcs (shots/20)
- `ksr` "střed", "zadej poloměr (F4 interaktivně) : [10]" type it + Enter. (`kdi` on r 20 read ⌀40: exact.)
- `ksb` "střed", "bod na kružnici".
- `k3b` "1.bod", "2.bod", "3.bod". "nesprávný vstup" if in line; "souhlasné polohy" if two points coincide.
- `k2b` radius first ("zadej poloměr…"), "1.bod", "2.bod", "strana středu kružnice".
- `2ek` "Zadej první položku", "Zadej druhou položku" (lines/circles), "Zadej rádius :[10]": circle tangent to both, on
  the picked side. Done with two lines at a corner.
- `tg3` three items "Zadej první/druhou/třetí položku": the incircle of a triangle came out.
- `otv` Skupina otvorů: dialog Množina otvorů: do kruhu / do řady (in a circle / in a row), průměr (diameter), počet
  (count). Circle: "zadej střed kruhu", "zadej střed prvního otvoru"; row: "zadej střed prvního otvoru", "zadej střed
  posledního otvoru". The second click was not taken (twice) and nothing was drawn.
- `osr` "střed", then ONE line "zadej poloměr,počáteční a koncový úhel (F4 interaktivně) : [10,0,360]": e.g.
  `25,30,150`. Angles counter-clockwise from the X axis.
- `osb` "střed", "bod na kružnici (F4 r z klávesnice) :", "poloha 1. okraje (F4 úhel)", "poloha 2. okraje (F4 přírůstek
  úhlu)". Counter-clockwise from 1st to 2nd.
- `o3b` "1.bod", "2.bod", "3.bod". `o2b` radius, "1.bod", "2.bod", "strana středu kružnice".
- `obt` radius, "zadej bod na kružnici" (end point), "vyber tečnu k oblouku", "zadej stranu poloměru (F4 větší úhel
  kružnice)". Prompts seen, result not.
- `2er` two items, "Zadej rádius :[15]": only the fillet arc is added, the lines are not trimmed.

### Editing (shots/23-27)
- `mpo` Mazání, erase: "vyber položku k vymazání (F4 mazaní celého výkresu)" (F4 erases the whole drawing), select,
  confirm. `und` (Undo menu, Shift+F8) brought the items back. Redo (`red`) not tried.
- Selecting, at item prompts: "Select-mody pro jednotlivé výběry : L P A S ^ C N D mez Bk …" and "Klávesy pro
  skupinové výběry : 1-8 V B Y T R I U O Q M G, X p…". Click an item, or click empty space and then the opposite corner
  ("definuj výřez zadej druhý roh"). Picked items are highlighted; confirm finishes. Letter meanings: help "Snap mody".
- `pos` Posun, move/copy: "odkud" (from), "kam" (to), "zadej počet kopií (0 smaže původní, F4 interaktivně, F3 po po…)
  [0]", "vyber položku pro posun", confirm. 1 copy from (20,40) to (20,90) gave the copy 50 mm up.
- `rot` Rotace: "střed rotace", "zadej úhel rotace (F4 interaktivně) : [30]", "počet kopií (0 smaže původní) :",
  "vyber položku k otočení". Positive = counter-clockwise (30° with 1 copy seen).
- `zve` Zvětšení, scale: "střed zvětšení", factor, "zadej počet kopií (0 smaže původní) :", "vyber položku ke
  zvětšení". Factor 2 about the lower-left corner doubled the square; repeats gave nested 20/40/80.
- `zrc` Zrcadlení, mirror: "zrcadlová osa (F4 tvorba osy)" pick a line, "zadej počet kopií (0 smaže původní) [1]",
  then select. A finished mirror was not obtained (my clicks came at the wrong prompt).
- `plo` Do plochy, rectangular array: "počátek rastru", "přesun v první řadě", "přesun ve druhé řadě" (two points give
  the spacing), "zadej počet kopií 1. a 2. řady (F4 interaktivně) : [1,1]", "vyber položku ke kopírováni". `3,2` gave
  a 4 x 3 field (copies plus original).
- `ekv` Ekvidistanty, offset: dialog "definuj tvorbu ekvidistanty": počet kopií, vzdálenost ekvid. (distance, 5),
  vytvoří se ve vzdálenosti / bodem (at distance / through a point), vedena k čarám, kružnicím / linii / dotvořené
  linii, jen k jednomu segmentu; Odměření vzdálenosti, OK. Then "vyber čáru nebo oblouk pro ekvidistantu", "strana pro
  ekvidistantu" (click the side). On a circle: concentric copies 5 mm apart (more rings than I meant; not resolved).
- `pro` Protáhnout, stretch: "vyber položky k protažení (uvnitř výřezu), výřez určí hranice…" two corners,
  "referenční bod protažení", "nová poloha referenčního bodu". Rectangle stretched from x 150 to 170.
- `ore` Odřezání hranicí, trim: "vyber hranici (F4 vytvoření hranice - úsečky)", "strana k oddělení" (click the side
  to CUT OFF), "vyber položku k rozdělení". Line 20-100 cut at x 60, right part gone.
- `nat` Natáhnout, extend: "vyber hranici…", "vyber položku k protažení". Line extended from 160 to 180.
- `dbo` split at point: "vyber čáru nebo oblouk k rozdělení", "pozice u bodu rozdělení".
- `dhr` split by boundary: first prompt "vyber hranici (F4 vytvoření hranice - úsečky)" only.
- `vsg` Vytržení segmentu, break: "posice u 1. přerušení", "posice u 2. přerušení", "položka pro přerušení". Points at
  300 and 320 left a 20 mm gap.
- `roh` Tvorba rohu, corner: "vyber 1. úsečku nebo oblouk k vytvoření rohu (F4 nebude zkrác…)", 2nd. Joined.
- `shr` Srážení hran, chamfer: two lines, "zadej vzdálenost 1. a 2. sražení (F4 vzdálenost a úhel) [1,1]".
- `zhr` Zaoblení hran, fillet: two lines, "zadej hodnotu zaoblení [1]"; 10 gave R10 with the lines shortened.
- `ckr` full circle from arc: "vyber oblouk", confirm; a 30-150° arc became a circle.
- `roz` Rozpad, explode: "vyber položky k rozpadu", select, confirm (result not checked).

### Measuring and info (shots/27)
- `vzd` Vzdálenost: "první bod", second; answers e.g. "vzdálenost = 30.1925, úhel = 9.43868e-014 / delta X = 30.1925,
  delta Y = 4.9738e-014" (decimal point here). Clicks without snap are only pixel-exact (0.49 mm at sheet zoom):
  use L / M / @ for exact values.
- `pol` Údaje o položce: "vyber položku"; dialog Typ (čára), Barva (7), Vrstva (1 obrys), Styl (1), and a list
  X(0)=, Y(0)=, dx, dy, délka (length), úhel (angle) for every vertex.
- `uhe` Úhel: "zadej způsob určení úhlu :" (menu; no further).

### Text (shots/28)
- `tex` Řádky textu: "počátek řádky (F3 interaktivně pod zvoleným řádkem, F4 atrib…)", "piš text"; Enter ends a
  line, empty line ends.
- `poz` Poznámka: "zadej text - max 10 řádků, 2xEnter konec (F4 parametry, F3 úh…)" / "Použij : <- -> Ins Del Bs Home
  End, ukončit : Enter", then "zvol polohu textu (F4 změna parametrů, F3 nastavení úhlu a ší…)": click, Enter.
- `etx` Přepis textu: "zvol text k přepsání", "zadej nový text :" with the old one to edit, Enter.

### Dimensions (shots/28). Every one must be confirmed after placing (click, then Enter) or Esc drops it.
- `kho` / `kve` horizontal / vertical: "první poloha", "druhá poloha", "poloha kóty (F4 změna textu, F3 tvar kóty)
  text : 59,8981". With snap key L pressed before each click, the two ends of a rectangle side gave 59,8981
  (rectangle clicked as 60) and 39,932 (40). Arrows, white, layer kota; text is the measured value, not rounded.
- `ksi` aligned: same order; diagonal of that rectangle drawn.
- `kdi` diameter: "vyber kružnici", "poloha kóty (F4 změna textu, F3 styl kóty) text : ¤ 40" (⌀40).
- `kra` radius: "vyber oblouk" (a circle is accepted), "poloha kóty (F4 text, F3 střed oblouku, styl) text : R 20".
- `kuh` angle: "první úsečka", "druhá úsečka (F4 úhel >180, F3 kótovat doplňkový úhel)", "poloha kóty … text : 90°".
- `khz` / `khr` baseline / chain: points one after another in the first-position prompt, "poloha kóty … text : 29,7055",
  place, confirm; both drawn.
- `khd` puts ⌀ before the value, `hza` puts M (thread): seen "M 30,1925".
- `kdr` roughness: dialog "definuj značku drsnosti": základní značka / obrobeno (uzavřená) / neobrobeno (kroužek),
  list 25 12,5 6,3 3,2 1,6 0,8 0,4 0,2 0,1 0,05, field hodnota drsnosti (1,6), Atributy textu, OK. Then "zadej
  umístění (F4 do rohu výkresu, F3 prodloužit vynášecí čáru)" (pick a line), "zadej směr značky". Placed.
- `ksv` welds: dialog "kótování svarů": způsob spojení, provedení svaru (po obvodu, montážní, prostřídané), rozměr
  svaru 5, počet 1, délka 30, mezera, značka tvaru / povrchu, umístění, uložit/vyjmout, překreslit, reset hodnot.
  Then "zadej polohu šipky", further points, Enter. Placed: "5 ◣ 1 x 30".
- `ktp` form/position tolerance: dialog "geometrické tolerance": tolerance / základna (datum), hodnota tolerance 0,01,
  lokální tolerance 5, primární/sekundární/terciální základna, další/předchozí řádek. Then "zadej polohu šipky",
  "zadej bod lomené čáry (Enter - umístění značky)", "zadej polohu značky (Enter - konec)". Not seen finished.

### Hatching (shots/29, 31)
- `sra` Šrafování: "zadej úhel a vzdálenost šraf (F4 šrafy křížem) : [45,2]", then "vyber položky (F3 hranice +
  úsečky), opak. - poloaut. hranice…": click the boundary items (or a window), confirm. Rectangle hatched.
- `asr` Aut. šraf.: angle/distance, "ukaž segment hranice šraf, F4 dočasně znevidit. segment, F3 o…" (click one edge),
  "ukaž stranu, která je šrafována" (click inside), "ukaž hranici šraf - Enter konec…", confirm. Rectangle hatched.
- `srv` pattern hatching: dialog "vyber vzor šraf": preview, hustota rozteče ++ + - --, Další / Předchozí, OK.

### Layers, colours, line types (shots/29)
- `nvs` (F8) Vrstvy: layers 0 (white), obrys (yellow, outlines), osa (axes), kota (dimensions), srafy (hatching), pomoc
  (red, auxiliary); buttons Nová, Změnit, Zruš vrstvu (new/change/delete), Nastav jen barvu / jen styl, OK.
- `mpe` Pera: select, confirm, popup "Vyber barvu" 1 white, 2 red, 3 green, 4 blue, 5 cyan, 6 magenta, 7 yellow,
  8 dark red, 9 dark cyan/blue (help calls 9 tmavomodrá).
- `mst` Styl čáry: popup "Vyber styl" 1-7: 1 plná (solid), 2 tečkovaná, 3 čerchovaná, 4 krátce čárkovaná, 5 dlouze
  čárkovaná, 6 phantom, 7 čerchovaná (names from help).

### Frame, title block, blocks, libraries (shots/30, 31)
- `ram` Rámeček výkresu: draws the double frame of the sheet format (A3) at once, no questions.
- `!razkus`: "makro nelze spustit". Other macros not run.
- Menu Knihovny: Šrouby, Podložky, Matice, Kolíky a pera, Ložiska, Ložiska SKF, Drážkování, závity, Válcované profily,
  Kroužky a ostatní, Příruby, Hydraulika, Elektro, Pneu, Tolerance, Svary, Razítka (screws, washers, nuts, pins and
  keys, bearings, SKF bearings, splines and threads, rolled sections, rings, flanges, hydraulics, electrical,
  pneumatics, tolerances, welds, title blocks).
- Šrouby opens "GrafickaKnihovna - vyber prvek", pictures labelled ČSN EN 24014, 24015, 28765, 24017, 28676, ČSN 02
  1143, 1208, ČSN EN ISO 1207, ČSN 02 1146, ČSN EN ISO 2009, ČSN 02 1174, 1176, 1178, arrow DALŠÍ (next), Zpět, Ven.
  Razítka shows title-block forms and a tile "RAZÍTKA OZUBENÍ" (gear data tables). Nothing inserted.
- `ibl` integrate block: "zadej referenční bod", "vyber položky pro integraci" (modes say "blok lze"); confirming did
  not move on to a name, so no block was made.

### Snaps, number entry, aids
- One-shot snap: press the letter at a point prompt, then click near the item (L = line end tried: works).
  Permanent ones: menu Snap (not tried).
- `ape` (F7): dialog aperture 2-14 px (default 8), crosshair full screen / 256x256 / 32x32, read-out absolute x,y,z /
  dx,dy,dz / radial r, angle.
- `ste` (F9): dialog "zadej krokový pohyb 2D kurzoru", dx/dy, buttons Zrušit krokový pohyb, OK. While on, "S" shows
  under the x/y read-out, which steps in round values (5.00 with step 5). Under Wine the program then read the pointer
  about 8 px off the mouse.

## 0b. Third pass (2D, finishing and never-run commands; results checked with `pol` where numbers are given)
Sheets: work folder e3/sNN.png (copies of the telling ones in shots/).

- [x] `tan`: "vyber první kružnici k tvorbě tečny", "vyber druhou kružnici k tvorbě tečny": click each circle near where the
  tangent should touch; the line appears at the second click, no confirm; repeats. Circles R20, R30, centres about 100
  apart: line length 99,328, both ends exactly on the circles (`pol`). Picks need aperture 14.
- [ ] `otv`: dialog "Množina otvorů" (do kruhu / do řady, průměr, počet, OK). Row: "zadej střed prvního otvoru", then
  (help/earlier pass) the last one. Neither a click, a typed point (`k`, `60,100`) nor the right button advanced past the
  first-hole prompt, in circle or row mode; no holes were ever drawn (fails under Wine here; cause unknown).
- [x] `nca`: dialog, OK, "zadej bod středové čáry (F4 další volba)": click points, right button stores. Offsets 8 and 10,
  radius 25: two pairs of lines with rounded corners. `pol`: an outer line at y = axis+10 (140,125), ending 25 short of
  the corner. "středová čára" is ticked by default; clicked off, no centre line is stored.
- [x] `hri`: dialog (radius 1, chamfer 1), OK, "ukaž posici - výchozí bod" (start of the axis), then "ukaž posici (F4 další
  volba), Enter konec": each click = end of a step (x = length, distance from axis = radius). Three clicks + Enter gave a
  three-step shaft with chamfered ends, yellow; the command then asks for a new start point.
- [x] `zrc`: "zrcadlová osa (F4 tvorba osy)" (click a line, it turns dim), "zadej počet kopií (0 smaže původní) : [1]",
  "zadej hodnotu zrcadlení (-1 obyčejné zrcadlení) : [-1]" (help: other values also scale across the axis), "vyber
  položku k zrcadlení", click items, right button. Rectangle x 40-80 mirrored about x=120 landed at 159,7-199,7.
- [x] `roz`: "vyber položky k rozpadu", click, right button. Checked: a rectangle (one closed polyline) became separate
  2-point lines (`pol` on a side: one segment).
- [x] `ibl`: "zadej referenční bod"; "vyber vazební body - max 32, Enter konec" (connection points, may be none or some);
  right button/Enter; "vyber položky pro integraci"; click items; right button; dialog "vyber název atributu bloku nebo
  asociace" (množství, název - rozměr, norma roz., materiál, materiál výchozí, třída odpadu, čistá hmotnost, hrubá
  hmotnost, číslo výkresu, posice ...; prompt "blok : <nový>"); OK/Enter makes the block. `pol`: "Typ: blok", layer = the
  current one (kota here), not the layer of the lines.
- [x] `kve`: `L` + click both ends, click the text place, Enter: stored; 30 mm side reads "30,1925" (pixel clicks).
- [x] `ktp`: dialog, OK, "zadej polohu šipky", "zadej bod lomené čáry (Enter - umístění značky)", Enter, "zadej polohu
  značky (Enter - konec)", click, Enter: the frame "0,01 M / 5 | A M" is drawn (no leader was visible with no bend points).
- [x] `eda`: menu Editovat, doplnit / Vyřadit (remove) / Zpět / Ven; "vyber blok nebo asociaci k editaci atributů (F4
  preference bl…)"; click the block: the same attribute list. No value was typed in.
- [x] `eab`: "vyber blok nebo linii k editaci názvu a doplňku názvu"; click; "zadej jméno - []" (left empty).
- [x] `ubl` (save block to file): refused at once, dialog "demo nepíše na disk".
- [x] `vbl`: dialog "vyber blok :" with defined paths (lib\, draw\), Přípony `*.bkb`, `*.dxf`, `*.igs` (greyed), folder and
  file lists. Click the draw\ button, tick *.dxf, click a file in the list (typing a name looked for .bkb: "soubor
  draw\block.bkb nenalezen"). Then "poloha vkládacího bodu (F4 rotace+zvětšení+do 0,0 , F3 nový v…)": click, Enter.
  Inserting our block.dxf worked. **So a DXF can be brought into a drawing this way.**
- [x] Part from a library (Knihovny > Šrouby > picture ČSN EN 24014): dialog with lists "označení" (M1.6 ... ) and
  "délka [mm]", vykreslení: celý z boku / pouze hlava z boku / v ose, and "hodnoty proměnných". M6, length 40: d 6, l 40,
  b 18, k 4, s 10, d1 4.773. OK, "poloha referenčního bodu (F4 rotace+zvětšení+ do 0,0 , F3 nov…)": click (preview),
  Enter places it; the prompt stays for more copies, Esc ends.

### Third pass, part 2: texts, attributes, construction lines, sets, symbols, settings
- [x] `ptx` (move text lines): "vyber řádky textu k posunu", click, right button; "vyber řádek, podle kterého se provede
  posun" (the line to drag by). The move itself was not completed [ ].
- [ ] `stx`: "vyber text ke změně šířky" (pick missed once; not completed).
- [x] `atx`: dialog "nastavení atributů grafických textů" first: výška textu (3), úhel (0), sklon (slant, 0), relativní
  šířka (1), meziřádková rozteč (1.7), Referenční bod (Dole vlevo), Font textu (simplex), "které parametry textu se budou
  modifikovat ?" atributy / referenční bod / font; OK; "vyber text nebo kótu ke změně textových atributů", click, right
  button. Height 10 with "atributy" ticked made the line visibly bigger.
- [ ] `ztx` (justify): menu doleva / doprostřed / doprava (left/centre/right), then "poloha, ke které se text zarovná
  (x souřadnice)". Not completed.
- [x] `ekt`: "zvol kótu k přepsání", click the dimension; "zadej nový text (starý = 79,8641) (F4 změna atributů, F3
  toler…)", editable with <- -> Ins Del Bs Home End, Enter. Left unchanged here; F3 (tolerances) not seen.
- [x] `pkt`: "zvol kótu nebo text k posunu", click, right button, "zadej novou polohu textu", click, Enter: only the text
  moved; the dimension line stayed.
- [x] `mvr`: moves picked items to the **current** layer: "vyber položku k modifikaci do vrstvy 1" (prompt only) .
- [x] `zne`: "vyber položku ke zneviditelnění", click, right button: hidden. `zvi`: menu Položky / Vrstvy (items/layers);
  Položky asks "zviditelnit položky v celém výkresu ?" (Ano = whole drawing); Ano brought it back.
- [ ] `mpe`, `mst`: popup "Vyber barvu :" (1 white, 2 red, 3 green, 4 blue, 5 cyan, 6 magenta, 7 yellow, 8 dark red,
  9 dark cyan) and "Vyber styl :" (1-7 line pictures) open after pick + right button; clicks on the numbered buttons did
  nothing here (unlike other menus).
- [x] `vkv` "poloha vodorovné konstrukční čáry", `skv` "poloha svislé konstr. čáry": click, Enter; a dotted line across
  the whole screen; repeats. `mvk` (erase all): "jsi si jist ? [n]" Ano/Ne; Ano removed both.
- [x] `pmn`: menu Množinu 1-8 (set 1-8; status "rozšířit" = extend), then "vyber položku k přidání do množiny 1".
  `kmn`: same menu, status "označit" (mark). Sets themselves not checked further; `vmn`, `smn` not run.
- [x] `vls` (insert symbol): list "vyber symbol" (1 přímosti, 2 rovinnosti, 3 kruhovitosti, 4 valcovitosti, 5
  tvaru_profilu, 6 tvaru_plochy, 7 rovnobeznosti, 8 kolmosti, 9 sklonu, 10 umisteni, 11 soustrednosti, 12 soumernosti,
  ... scrolls); "poloha referenčního bodu (F4 rotace, F3 zvětšení)", click, Enter: symbol 1 (a straight stroke) placed.
- [x] `vsy` (make symbol): "zadej referenční bod", "vyber vazební body - max 32, Enter konec", Enter/right, "vyber
  položky pro uložení", click, right button; "číslo symbolu (F3 uložit styl a barvu čar, F4 obsah knihovny)" / "styl a
  barva čar se u tohoto symbolu neukládá - u vyvolání je…" [22]. Saving it (Enter) was not observed.
- Settings dialogs (opened and read, values as delivered, nothing changed):
  `tpr` texts: as `atx` without the "modify" boxes.
  `kpr` dimensions: vzdálenost kóty od kótovací čáry 1, vzdálenost mezi kótami 7, přesah vynášecích čar 1, vynášecí čára
  od kótovaného bodu 0, Y dolní tol. -0.2, Y horní tol. 0.7 (both times text height), poměrná výška textu tolerance 0.5,
  X posice textu tolerance 0.8, měřítko kótování 1; decimals žádné/1/2/3/4/optimální; angles stupně, minuty, vteřiny or
  stupně a desetiny; buttons parametry textu, další nastavení.
  `spr` arrows: délka šipky na začátku 3.75, na konci 3.75; na začátku / na konci / na začátku i konci; styl šipky.
  `ces` paths ("vyber cestu k nastavení"): výkresy draw\ (.\, .\), bloky draw\ (lib\, .\), symboly draw\, parametrické
  bloky .\, on-line helpy, ikonové menu, makra 1./2. volba, grafické knihovny 1./2. volba (lib\, .\).
  `for` sheet: A4 220 x 307, A3 430 x 307, A2 604 x 430, A1 851 x 604, A0 1199 x 851, formát definovat.
  `zvu`: one box "varovný zvukový výstup" (warning sound).
- [x] Title block: Knihovny > Razítka (title-block forms; tile "RAZÍTKA OZUBENÍ" = gear data tables), click the first
  form, "poloha vkládacího bodu (F4 rotace+zvětšení+do 0,0 , F3 nový v…)", click where its **lower right corner** goes,
  Enter. Then `zin`: dialog "vyber informační masku jako předlohu informace", click the lib\cfg\ path button, click
  `stand.ims`; "vykreslit informace do razítka - tabulky ? (existující texty nesmaže)" Ano; list "vyber typ negrafické
  informace k zadání" (NÁZEV, ČÍSLO VÝKRESU, MĚŘÍTKO, POČET KUSŮ, NÁZEV - ROZMĚR, POLOTOVAR, MAT. KONEČNÝ, MAT. VÝCHOZÍ,
  TŘÍDA ODPADU, Č. VÁHA ... : name, drawing number, scale, quantity, ...); click NÁZEV, "text :" type, Enter, OK;
  "zadej referenční bod razítka": click the title block's lower right corner, Enter. The typed "DESKA 1" appeared in green
  in the NÁZEV box. `pri` (mask): same file dialog, not taken further.

## Screen
Menu bar (top): Soubor, Menu, Pohled, Snap, Výběr, Knihovny, Nastavení, Undo, Redo, Internet, Help, 3D. Black drawing area;
top right box: current layer name, colour square, line style, x/y read-out; icon bar (4 columns) below it; prompt line at the bottom.

## Keys (cfg/fkeys.cz, cfg/ctrlk.cz; from the files)
F1 hci (help on current activity); F2 ulo (save); F3 f3opt (F3 choice); F4 f4opt (F4 choice); F5 zoom (zoom); F6 prk (redraw); F7 ape (cursor aperture, coordinate read-out); F8 nvs (layer settings); F9 ste (step mode); F10 ort (ortho mode); Shift+F1 manb (manual, go back); Shift+F2 man (manual); Shift+F3 info (status report); Shift+F4 ucs (user coordinate system); Shift+F5 pr2 (old/new export from 3D); Shift+F6 reg (regenerate); Shift+F7 red (redo); Shift+F8 und (undo); Shift+F9 cal (calculator); Shift+F10 nor (ortho off); Ctrl+a spt (union solids); Ctrl+b zne (hide items); Ctrl+c esc (leave command / Esc); Ctrl+d mpo (erase items); Ctrl+e arc (archive); Ctrl+f dvr (); Ctrl+g sit (grid); Ctrl+i vyv (open/new); Ctrl+k vbl (insert block); Ctrl+l car (line, free input); Ctrl+n poz (note (text)); Ctrl+o ekv (offset (equidistants)); Ctrl+p mpe (change pen of items); Ctrl+q tte (transform solids); Ctrl+r sms (delete a drawing file); Ctrl+s ulo (save); Ctrl+t pos (move); Ctrl+u zvi (unhide items); Ctrl+v kve (vertical dimension); Ctrl+w rte (subtract solids); Ctrl+x e32 (export 3D to 2D); Ctrl+y dpo (dynamic (dragged) move); Ctrl+z mte (modify solids).

`[x]` tried to completion, `[ ]` open. "help" marks facts read in lib/help/man.cz, not tried.

## 1. 2D menus (cfg/menu.cz)
- Soubor — File
  - [x] Otevřít/Nový    Tab — Open/New (`vyv`) TRIED, see section 5
  - [ ] Otevřít další — Open another (`dvy`)
  - [ ] Změna výkresu — Switch drawing (`_zvy`)
  - [ ] Zavřít — Close (`kvy`)
  - [ ] Uložit       Ctrl+S — Save (`ulo`) partly, see section 5
  - [ ] Uložit jako — Save as (`ulj`) partly, see section 5
  - [ ] Uložit část — Save part (`uca`)
  - [ ] Připojit výkres — Attach (merge) a drawing (`vca`)
  - Prohlížení — Browse
    - [ ] Výkresů — drawings (`vkr`)
    - [ ] Textů — texts (`vtx`)
  - [x] Export/Import — batch conversion (`hks`) TRIED, see section 5
  - Tisk — Print
    - [ ] Systémová tiskárna Windows — print to the default Windows printer (`wps`)
    - [ ] Tiskárny Windows — print (Windows printers) (`wpr`)
    - [ ] Tiskárny (drivery VariCAD) — print (VariCAD drivers, Unix style) (`xpr`)
    - [ ] Nastavení tisků — print settings (`ntw`)
  - Bloky — Blocks
    - [ ] Uložení bloku — save block (`ubl`)
    - [ ] Vyvolání bloku — insert block (`vbl`)
    - [ ] Tvorba bloku — integrate (create) block (`ibl`) — partly, section 0
    - [ ] Editace bloku-linie — edit block lines (`ebl`)
    - [ ] Editace atributů — edit attribute (`eda`)
    - [ ] Editace ref. bodu — edit block reference point (`erb`)
    - [ ] Editace názvu bloku — edit block name (`eab`)
    - [ ] Integrace linie — integrate line into block (`ili`)
  - Symboly — Symbols
    - [ ] Aktivace knihovny — activate symbol library (`akn`)
    - [ ] Vytvoření symbolu — create symbol (`vsy`)
    - [ ] Vložení symbolu — insert symbol (`vls`)
    - [ ] Integrace do symbolu — integrate into symbol (`isy`)
  - Archiv — Archive
    - [ ] Archiv — Archive (`arc`)
    - [ ] Uložit do archivu — add drawing to archive (`pda`)
    - [ ] Vyplnění razítek — fill in title block (`zin`)
    - [ ] Extrakt položek — extract block attributes (parts list) (`exa`)
    - [ ] Vložení textu — insert text file (`vlt`)
    - [ ] Výmaz dat z razítek — erase title-block data (`vyi`)
    - [ ] Výpis obsahu razítek — list title-block information (`vin`)
    - Nastavení masek — mask settings
      - [ ] Pro archiv a atributy — for archive and attributes (`ama`)
      - [ ] Pro razítka — for title blocks (`pri`)
      - [ ] Pro přenos archiv - razítka — archive-to-title-block transfer (`tkm`)
      - [ ] Pro přenos archivu do ASCII — archive to ASCII (`ema`)
  - [ ] Konec — Quit (`kon`)
- Menu — Menu (all drawing and editing commands)
  - Kreslení — Drawing
    - Čára — line
      - [x] Volný vstup — line, free input (`car`) TRIED, see section 5
      - [ ] Násobná čára — multiline (`nca`) — partly, section 0
      - [ ] Tangenty — tangent lines (`tan`) — partly, section 0
      - [x] Osy — axes (`osy`)
      - [x] Obdélník — rectangle (`obd`) TRIED, see section 5
      - [x] Mnohoúhelník — polygon (`mno`)
      - [x] Graf — graph (`gra`)
      - [ ] Hřídele — shafts (`hri`) — partly, section 0
    - Kružnice/Oblouky — Circles/Arcs
      - [x] Kružnice střed a poloměr — circle: centre and radius (`ksr`) (section 0)
      - [x] Kružnice střed a bod — circle: centre and point (`ksb`)
      - [x] Kružnice 3 body — circle: 3 points (`k3b`)
      - [x] Kružnice poloměr a 2 body — circle: radius and 2 points (`k2b`)
      - [x] Kružnice 2 body na tečně a poloměr — circle tangent to 2 items (`2ek`)
      - [x] Kružnice 3 body na tečně — circle tangent to 3 (`tg3`)
      - [x] Oblouk střed, poloměr a úhel — arc: centre, radius, angle (`osr`)
      - [x] Oblouk střed, bod a úhel — arc: centre, point, angle (`osb`)
      - [x] Oblouk 3 body — arc: 3 points (`o3b`)
      - [x] Oblouk poloměr a 2 body — arc: radius and 2 points (`o2b`)
      - [ ] Oblouk poloměr a bod na tečně — arc: radius and point to tangent (`obt`) — partly, section 0
      - [x] Oblouk 2 body na tečně a poloměr — fillet arc tangent to 2 items (`2er`)
      - [ ] Skupina otvorů — group of holes (`otv`) — partly, section 0
    - Body — Points
      - [x] Volný vstup — point, free input (`bod`)
      - [x] Na úsečce vzd. — points on segment, by distance (`buv`)
      - [x] Na úsečce počet — points on segment, by count (`bup`)
      - [ ] Na oblouku počet — points on circle/arc, by count (`bkr`)
    - Text — Text
      - [x] Poznámka — note (text) (`poz`)
      - [x] Řádky textu — lines of text (`tex`) (section 0)
      - [ ] Vlož. text. souboru — insert text file (`vlt`)
    - [x] Šipky — Arrows (`sip`)
    - Šrafování — Hatching
      - [x] Šrafování — Hatching (`sra`) (section 0)
      - [x] Aut. šraf. — automatic hatching (`asr`)
      - [ ] Šrafování vzorem — pattern hatching (`srv`) — partly, section 0
      - [ ] Aut. šraf. vzorem — automatic pattern hatching (`asv`)
      - [ ] Šrafování 3D řezu — section hatching (`srr`)
      - [ ] Šrafování 3D řezu vzorem — section pattern hatching (`srrv`)
      - [ ] Vytvořit vzor — define/set hatch pattern (`vsv`)
    - Kótování jednoduché — simple dimensions
      - [x] Vodorovné — horizontal dimension (`kho`) (section 0)
      - [ ] Svislé — vertical dimension (`kve`) — partly, section 0
      - [x] Šikmé — oblique (aligned) dimension (`ksi`)
      - [x] Průměr — diameter dimension (`kdi`)
      - [x] Poloměr — radius dimension (`kra`)
      - [x] Úhel — Angle (`kuh`)
      - [x] Drsnost — surface roughness symbol (`kdr`)
      - [x] Svary — welds (`ksv`)
      - [ ] Tolerance tvaru a polohy — form and position tolerances (`ktp`) — partly, section 0
    - Kótování sdružené — combined (chain/baseline) dimensions
      - [x] Vodorovné základna — horizontal dims from a baseline (`khz`)
      - [x] Vodorovné řetěz — horizontal chain dims (`khr`)
      - [ ] Vod. základna řetěz — horizontal chain-baseline dims (`hrz`)
      - [ ] Svislé základna — vertical baseline dims (`kvz`)
      - [ ] Svislé řetěz — vertical chain dims (`kvr`)
      - [ ] Svislé základna řetěz — vertical chain-baseline dims (`vrz`)
      - [ ] Šikmé základna — oblique baseline dims (`skz`)
      - [ ] Šikmé řetěz — oblique chain dims (`skr`)
      - [ ] Šikmé základna řetěz — oblique chain-baseline dims (`srz`)
    - Kótování předznačené — prefixed dimensions (diameter, thread)
      - [x] Vodorovné D — horizontal diameter (D) dim (`khd`)
      - [ ] Svislé D — vertical D dim (`kvd`)
      - [ ] Šikmé D — oblique D dim (`ksd`)
      - [x] Vodorovné závit — horizontal thread dim (`hza`)
      - [ ] Svislé závit — vertical thread dim (`vza`)
      - [ ] Šikmé závit — oblique thread dim (`sza`)
      - [ ] Průměr závit — thread diameter dim (`dza`)
    - Křivky — Curves
      - [x] Elipsy — ellipse (`eli`)
      - [x] Spline — spline (`spl`)
      - [ ] Editace spline — edit spline (`esp`)
  - Editace — Editing
    - [x] Mazání — Erase (`mpo`) TRIED, see section 5
    - Transformace — Transformations
      - [x] Posun — move (`pos`)
      - [x] Rotace — rotate (`rot`)
      - [x] Zvětšení — scale (`zve`)
      - [x] Do plochy — copy into the plane (array) (`plo`)
      - [ ] Zrcadlení — mirror (`zrc`) — partly, section 0
      - [x] Ekvidistanty — offset (equidistants) (`ekv`)
      - [x] Protáhnout — stretch (`pro`)
    - Dynamická transformace — Dynamic transformations
      - [ ] Rotace — dynamic rotate (`dro`)
      - [ ] Posun — dynamic (dragged) move (`dpo`)
      - [ ] Zvětšení — dynamic scale (`dzv`)
      - [ ] Posun a rotace — dynamic move and rotate (`dpr`)
    - Modifikace — Modify (properties)
      - [ ] Rozpad položek — explode items (`roz`) — partly, section 0
      - [ ] Rozpad fontu — explode font (text to lines) (`rbf`)
      - [ ] Čára částečného řezu — partial section line (broken line) (`pre`)
      - [ ] Vrstvy — Layers (`mvr`)
      - [ ] Pera — change pen of items (`mpe`) — partly, section 0
      - [ ] Styl čáry — change line style of items (`mst`) — partly, section 0
    - Modifikace 1 položky — Modify one item (geometry)
      - [x] Rozdělení bodem — split item at a point (`dbo`)
      - [ ] Rozdělení hranicí — split item by a boundary (`dhr`) — partly, section 0
      - [x] Odřezání hranicí — trim item by a boundary (`ore`)
      - [x] Natáhnout k hranici — extend item to a boundary (`nat`)
      - [x] Vytvořit celou kr. — make full circle from arc (`ckr`)
      - [x] Tvorba rohu — make a corner (`roh`)
      - [x] Vytržení segmentu — cut a segment out of an item (`vsg`)
      - [x] Srážení hran — chamfer edges (`shr`)
      - [x] Zaoblení hran — fillet edges (`zhr`) (section 0)
    - [ ] Zneviditelnění — Hide (`zne`)
    - [ ] Zviditelnění — Unhide (`zvi`)
    - Kóty a text — Dimensions and text
      - [x] Přepis textu — rewrite text (`etx`)
      - [ ] Změny atr. textu — change text attributes (`atx`)
      - [ ] Zarovnání textu — justify text (`ztx`)
      - [ ] Posun řádku — move a text line (`ptx`)
      - [ ] Přepis a tol. kóty — rewrite dimension and tolerance (`ekt`)
      - [ ] Změna šířky textu — change text width (`stx`)
      - [ ] Posun textu kóty — move dimension text (`pkt`)
  - Výpočty — Calculations
    - [ ] Tlačná pružina — compression spring calculation (`tla`)
    - [ ] Tažná pružina — tension spring calculation (`taz`)
    - [ ] Perový spoj — feather-key joint calculation (`vps`)
    - [ ] Drážkování — spline joint calculation (`vds`)
    - [ ] Šrouby — screws (`vss`)
    - [ ] Kolíky — pin calculation (`vkk`)
    - [ ] Krut — torsion calculation (`vkh`)
    - [ ] Ložiska — bearings (`vlo`)
    - [ ] Řemenový převod — belt drive calculation (`vrp`)
    - [ ] Čelní ozubení — spur gear calculation (`vcs`)
    - [ ] Kuželové ozubení — bevel gear calculation (`vks`)
    - [ ] Ohyb nosníku — shaft bending calculation (`voh`)
    - [ ] Rozviny — surface development (`rzv`)
    - [ ] Výpočet plochy — 2D area properties (`chp`)
    - [ ] Kalkulačka — calculator (`_cal`)
  - Makra — Macros
    - [ ] Tvorba makra — record a macro (`tma`)
    - [ ] Makro Vyvolání ukázkového výkresu — macro: open sample drawing (`!vykr`)
    - [ ] Makro Vytvoření archivu — macro: create archive (`!arc`)
    - [ ] Makro Výstup na oddělený kusovník — macro: separate parts list (`!exa1`)
    - [ ] Makro Výstup na kusovník — macro: parts list (`!exa`)
    - [ ] Makro Rámeček — macro: frame (`!ram`)
    - [ ] Makro Razítko s kusovníkem — macro: title block with parts list (`!razkus`)
    - [ ] Makro Vyplnit rohové razítko — macro: fill title block (`!zin`)
    - Makro Řádky kusovníku — parts-list rows
      - [ ]  1 řádek kusovníku — 1 parts-list row (`!kus`)
      - [ ]  5 řádků kusovníku — 5 rows (`!kus5`)
      - [ ] 10 řádků kusovníku — 10 rows (`!kus10`)
      - [ ] 15 řádků kusovníku — 15 rows (`!kus15`)
      - [ ] 20 řádků kusovníku — 20 rows (`!kus20`)
      - [ ] 22 řádků kusovníku — 22 rows (`!kus22`)
  - Kontrola — Check/query
    - [ ] Souřadnice — typed coordinates (`sou`)
    - [x] Vzdálenost — query distance (`vzd`) TRIED, see section 5
    - [ ] Úhel — Angle (`uhe`) — partly, section 0
    - [x] Údaje o položce — item information (`pol`)
    - [ ] Kontrola vrstev — check layer usage (`vrs`)
    - [ ] Reparace bloků — repair blocks (`rep`)
  - Množiny — Selection sets
    - [ ] Přidání do množiny — add to a selection set (`pmn`)
    - [ ] Vypuštění z množiny — remove from a set (`vmn`)
    - [ ] Vypustit celou množ. — empty a whole set (`smn`)
    - [ ] Kontrola množin — check sets (`kmn`)
  - Kreslící pomůcky — Drawing aids
    - [ ] Síť — grid (`sit`)
    - Vodorovné kon. čáry — horizontal construction lines
      - [ ] Volný vstup — horizontal construction line, free (`vkv`)
      - [ ] Přírůstkem — horizontal construction line, by increment (`vkp`)
      - [ ] Absolutní — horizontal construction line, absolute (`vka`)
      - [ ] Tangenciální — horizontal construction line, as tangent (`vkt`)
    - Svislé kon. čáry — vertical construction lines
      - [ ] Volný vstup — vertical construction line, free (`skv`)
      - [ ] Přírůstkem — vertical c.l., by increment (`skp`)
      - [ ] Absolutní — vertical c.l., absolute (`ska`)
      - [ ] Tangenciální — vertical c.l., tangent (`skt`)
    - Kon. čáry úhlu 1 — construction lines at angle 1
      - [ ] Volný vstup — angle-1 construction line, free (`1kv`)
      - [ ] Přírůstkem — angle-1 c.l., increment (`1kp`)
      - [ ] Absolutní — angle-1 c.l., absolute (`1ka`)
      - [ ] Tangenciální — angle-1 c.l., tangent (`1kt`)
      - [ ] Nastavení úhlu 1 — set angle 1 (`1kn`)
    - Kon. čáry úhlu 2 — construction lines at angle 2
      - [ ] Volný vstup — angle-2 c.l., free (`2kv`)
      - [ ] Přírůstkem — angle-2 c.l., increment (`2kp`)
      - [ ] Absolutní — angle-2 c.l., absolute (`2ka`)
      - [ ] Tangenciální — angle-2 c.l., tangent (`2kt`)
      - [ ] Nastavení úhlu 2 — set angle 2 (`2kn`)
    - Mazaní kon. čar — erase construction lines
      - [ ] Vodorovné — erase one horizontal c.l. (`m1v`)
      - [ ] Svislé — erase one vertical c.l. (`m1s`)
      - [ ] Úhel 1 — erase one angle-1 c.l. (`m11`)
      - [ ] Úhel 2 — erase one angle-2 c.l. (`m12`)
      - [ ] Všechny vodorovné — erase all horizontal c.l. (`mvv`)
      - [ ] Všechny svislé — erase all vertical c.l. (`mvs`)
      - [ ] Všechny úhel 1 — erase all angle-1 c.l. (`mv1`)
      - [ ] Všechny úhel 2 — erase all angle-2 c.l. (`mv2`)
      - [ ] Úplně všechny — erase all construction lines (`mvk`)
    - [x] Rámeček výkresu — drawing frame (`ram`)
  - Vstupy ze 3D — Input from 3D
    - [ ] Reexport do výkresu — re-export to drawing (`r32`)
    - [ ] Změnit pořadí vykreslení exportů — change export drawing order (`zpx`)
    - [ ] Zrušit předchozí export ze 3D — cancel previous 3D export (`zpe`)
    - [ ] Zrušit všechny reexporty — cancel all re-exports (`zrv`)
    - [ ] Zrušit vybraný reexport — cancel a chosen re-export (`zre`)
  - [ ] Ven                  Esc — Leave (Esc) (`esc`)
- Pohled — View
  - [ ] Překreslit — redraw (`_prk`)
  - [ ] Regenerace — regenerate (`_reg`)
  - [ ] Předchozí — previous zoom (`_zpr`)
  - [ ] Výřez — zoom window (`_vyr`)
  - [ ] Pohled sokolí oko — bird's-eye view (`_poh`)
  - [ ] ZOOM   Shift+výb.tl.myši — dynamic zoom (`_zdy`)
  - [ ] PAN     Ctrl+výb.tl.myši — pan (`_pan`)
  - [x] Vše — zoom all (`_zau`) TRIED, see section 5
  - [x] Formát výkresu — zoom to sheet format (`_zfo`) TRIED, see section 5
  - [ ] Starý-nový export ze 3D — old/new export from 3D (`pr2`)
  - [ ] Uložit pohled — save view (`_zul`)
  - [ ] Vyvolat pohled — recall view (`_zvv`)
- Snap — Snap
  - Trvale — permanent snap modes
    - [ ] Zrušit nastavení — clear permanent snaps (key ``0`)
    - [ ] Konec čáry — line end (key ``L`)
    - [ ] Konec oblouku — arc end (key ``A`)
    - [ ] Střední bod — midpoint (key ``M`)
    - [ ] Střed oblouku — arc centre (key ``@`)
    - [ ] Nejbližší — nearest (key ``O`)
    - [ ] Průsečík — intersection (key ``X`)
    - [ ] Bod — point (key ``P`)
    - [ ] Referenční bod — reference point (key ``Z`)
    - [ ] Vazební bod — constraint point (key ``S`)
    - [ ] Konstrukční čáry — construction lines (key ``C`)
    - [ ] 1. kvadrant — 1st quadrant (key ``1`)
    - [ ] 2. kvadrant — 2nd quadrant (key ``2`)
    - [ ] 3. kvadrant — 3rd quadrant (key ``3`)
    - [ ] 4. kvadrant — 4th quadrant (key ``4`)
  - Jednorázově — one-shot
    - [ ] Konec čáry        L — line end (key `>L+`)
    - [ ] Konec oblouku     A — arc end (key `>A+`)
    - [ ] Střední bod       M — midpoint (key `>M+`)
    - [ ] Střed oblouku     @ — arc centre (key `>@+`)
    - [ ] Nejbližší         O — nearest (key `>O+`)
    - [ ] Průsečík          X — intersection (key `>X+`)
    - [ ] Bod               P — point (key `>P+`)
    - [ ] Referenční bod    Z — reference point (key `>Z+`)
    - [ ] Vazební bod       S — constraint point (key `>S+`)
    - [ ] Konstrukční čáry  C — construction lines (key `>C+`)
    - [ ] 1. kvadrant       1 — 1st quadrant (key `>1+`)
    - [ ] 2. kvadrant       2 — 2nd quadrant (key `>2+`)
    - [ ] 3. kvadrant       3 — 3rd quadrant (key `>3+`)
    - [ ] 4. kvadrant       4 — 4th quadrant (key `>4+`)
  - Úhel — Angle
    - [ ] Doleva   L — angle: left (key `?L+`)
    - [ ] Doprava  R — angle: right (key `?R+`)
    - [ ] Nahoru   U — angle: up (key `?U+`)
    - [ ] Dolu     D — angle: down (key `?D+`)
  - [ ] Souřadnice            K — typed coordinates (key `>K-`)
  - [ ] Dx Dy                 D — relative dx,dy (key `>D-`)
  - [ ] Radiálně              R — polar (radius, angle) (key `>R-`)
  - [ ] Průsečík prodloužení  F — intersection of extensions (key `>F-`)
  - [ ] Od kraje úsečky       G — from the end of a segment (key `>G+`)
  - [ ] Z posice pod úhlem    B — from a position at an angle (key `>B-`)
  - [ ] Kolmo                 # — perpendicular (key `>#-`)
  - [ ] Tečně                 T — tangent (key `>T-`)
  - [ ] Mezi body             E — between points (key `>E-`)
  - [ ] Střed souřadnic       W — origin (key `>W-`)
  - [ ] Dynamický navigátor   + — dynamic navigator on (key `>+-`)
  - [ ] Zrušit dyn. navigátor - — dynamic navigator off (key `>--`)
- Výběr — Selection
  - Jednotlivé položky — single item types
    - [ ] Čára              L — line (key `"L+`)
    - [ ] Bod               P — point (key `"P+`)
    - [ ] Oblouk, kružnice  A — arc, circle (key `"A+`)
    - [ ] Symbol            S — symbol (key `"S+`)
    - [ ] Šipka             ^ — arrow (key `"^+`)
    - [ ] Šrafy             C — hatching (key `"C+`)
    - [ ] Text              N — Text (key `"N+`)
    - [ ] Kóta              D — dimension (key `"D+`)
  - Předdefinované množiny — predefined sets
    - [ ] Množina1   1 — selection set 1 (key `"1-`)
    - [ ] Množina2   2 — selection set 2 (key `"2-`)
    - [ ] Množina3   3 — selection set 3 (key `"3-`)
    - [ ] Množina4   4 — selection set 4 (key `"4-`)
    - [ ] Množina5   5 — selection set 5 (key `"5-`)
    - [ ] Množina6   6 — selection set 6 (key `"6-`)
    - [ ] Množina7   7 — selection set 7 (key `"7-`)
    - [ ] Množina8   8 — selection set 8 (key `"8-`)
  - [ ] Výběr/vyřazení        X — select/deselect (key `"X-`)
  - [ ] Výhradně uvnitř       R — window: exclusively inside (key `"R-`)
  - [ ] Uvnitř                I — inside (key `"I-`)
  - [ ] Venku                 U — outside (key `"U-`)
  - [ ] Výhradně venku        O — exclusively outside (key `"O-`)
  - [ ] Dle vrstvy            V — by layer (key `"V-`)
  - [ ] Dle barvy             B — by colour (key `"B-`)
  - [ ] Dle stylu             Y — by line style (key `"Y-`)
  - [ ] Dle typu              T — by type (key `"T-`)
  - [ ] Těleso ze 3D          M — solid from 3D (key `"M+`)
  - [ ] Pohled ze 3D          G — view from 3D (key `"G+`)
  - [ ] Dynamický navigátor   + — dynamic navigator on (key `"+-`)
  - [ ] Zrušit dyn. navigátor - — dynamic navigator off (key `"--`)
- Knihovny — Libraries (standard parts)
  - [ ] Šrouby — screws (`@sby97`)
  - [ ] Podložky — washers (`@podlo97`)
  - [ ] Matice — nuts (`@mp97`)
  - [ ] Kolíky a pera — pins and keys (`@kol97`)
  - [ ] Ložiska — bearings (`@loz97`)
  - [ ] Ložiska SKF — SKF bearings (`@skf`)
  - [ ] Drážkování, závity — splines, threads (`@dra97`)
  - [ ] Válcované profily — rolled sections (`@42-97`)
  - [ ] Kroužky a ostatní — rings and others (`@kro97`)
  - [ ] Příruby — flanges (`@pby`)
  - [ ] Hydraulika — hydraulics (`@hy0`)
  - [ ] Elektro — electrical (`@wq`)
  - [ ] Pneu — pneumatics (`@pneu`)
  - [ ] Tolerance — tolerances (`ktp`) — partly, section 0
  - [x] Svary — welds (`ksv`)
  - [ ] Razítka — title blocks (`@rr`)
- Nastavení — Settings
  - [x] Vrstvy — Layers (`_nvs`) (section 0)
  - [x] Step                F9 — step mode (`_ste`) TRIED, see section 5
  - [ ] Ortho              F11 — ortho (`_ort`)
  - [ ] Ortho vypne  Shift+F11 — ortho off (`_nor`)
  - [ ] Síť — grid (`_sit`)
  - [ ] Kóty — dimension parameters (`kpr`)
  - [ ] Text — Text (`tpr`)
  - [ ] Šipky — Arrows (`spr`)
  - [ ] Změnit formát výkresu — change drawing format (`for`)
  - [ ] Změna jednotek — change units (`zje`)
  - [ ] Změna měřítka — change scale (`zme`)
  - [ ] Formáty - jednotky — formats and units (`jed`)
  - [ ] Značky svarů — weld marks (`nzs`)
  - [ ] Uložit nastavení — save settings (`imp`)
  - Nastavení systému — system settings
    - [ ] Barvy — colours (`nba`)
    - [ ] Paleta barev — palette (key `Npa`)
    - [ ] Cesty souborů — file paths (`ces`)
    - [ ] Zálohování výkresů — drawing backup (`zal`)
    - [ ] Display, kružnice — display, circles (`scr`)
    - [ ] OpenGL — OpenGL (`ngl`)
    - [ ] Typ výřezu výběru položek — selection window type (`n2v`)
    - [x] Kursor, výpis souřadnic — cursor, coordinate read-out (`ape`)
    - [ ] Zvuk — sound (`zvu`)
    - [ ] Vlastnosti oken — window properties (`nwi`)
    - [ ] Velikosti fontu — font sizes (`nfo`)
    - [ ] Umístění těles 3D — 3D body placement (`n3l`)
    - [ ] Poloha panelu editace 3D — 3D edit panel position (`n2e`)
    - [ ] Pohyb myši — mouse movement (`nmy`)
    - [ ] Mapování tlačítek myši — mouse button mapping (`ntv`)
    - [ ] Mapování klávesnice — keyboard mapping (`nkl`)
    - [ ] Malá a velká písmena — upper/lower case (`zst`)
    - [ ] Uprade menu nové verze — upgrade menus from new version (`upg`)
    - [ ] Editace knihoven — edit libraries (`edt`)
    - [ ] Tvorba IGES — IGES output (`igso`)
    - [ ] Načítání IGES — IGES input (`igsi`)
    - [ ] Další nastavení — more settings (`dns`)
  - Nastavení masek — mask settings
    - [ ] Pro archiv a atributy — for archive and attributes (`ama`)
    - [ ] Pro razítka — for title blocks (`pri`)
    - [ ] Pro přenos archiv - razítka — archive-to-title-block transfer (`tkm`)
    - [ ] Pro přenos archivu do ASCII — archive to ASCII (`ema`)
  - [ ] Nastavení tisků — print settings (`ntw`)
  - [ ] Vypsat informace — show information (`_info`)
- [x] Undo — undo (`und`)
- [ ] Redo — redo (`red`)
- Internet — Internet
  - [ ] Domovská stránka — internet: home page (`ind`)
  - [ ] Objednávky systému — internet: orders (`ino`)
  - [ ] Popis novinek — internet: news (`inn`)
  - [ ] Kopie nové verze — internet: download new version (`ini`)
  - [ ] Zaslání připomínek — internet: comments (`inz`)
  - [ ] Časté dotazy — internet: FAQ (`faq`)
  - [ ] Nastavení komunikace — internet settings (`nin`)
- Help — Help
  - [ ] Činnost             F1 — help on current activity (`_hci`)
  - [ ] Komunikace — help on communication (`_hco`)
  - [ ] Manuál — manual (`man`)
  - [ ] Manuál 3D — 3D manual (`man3`)
  - [ ] Manuál zpět   Shift+F1 — manual, go back (`manb`)
  - [ ] Nové — new features (`nov`)
  - [ ] O VariCADu — system information (`infs`)
- [ ] 3D — switch to model (3D) space (`3d`)
- (menu novloz97, not hung on the bar; from menu.cz)
  - [ ] Ložiska ČSN — CSN (Czech standard) bearings (`@loz97`)
  - Ložiska SKF — SKF bearings
    - [ ] Kuličková — deep-groove ball (`@skf_kl1`)
    - [ ] Naklápěcí kuličková — self-aligning ball (`@skf_nkl1`)
    - [ ] S kosoúhlým stykem — angular contact (`@skf_ks1`)
    - [ ] Válečková — cylindrical roller (`@skf_vl1`)
    - [ ] Jehlová — needle (`@skf_jhl1`)
    - [ ] Soudečková — spherical roller (`@skf_kl-s1`)
    - [ ] Kuželíková — tapered roller (`@skf_kuzl1`)
    - [ ] Axiální kuličková — thrust ball (`@skf_akul1`)
    - [ ] Axiální válečková — thrust cylindrical roller (`@skf_avl1`)
    - [ ] Axiální jehlová — thrust needle (`@skf_ajl1`)
    - [ ] Axiální soudečková — thrust spherical roller (`@skf_asl1`)
    - [ ] Valivá tělíska — rolling elements (`@skf_valte`)
    - [ ] Příslušenství — accessories (`@skf_pri`)
- (menu skfmen, not hung on the bar; from menu.cz)
  - [ ] Kuličková — deep-groove ball (`@skf_kl1`)
  - [ ] Naklápěcí kuličková — self-aligning ball (`@skf_nkl1`)
  - [ ] S kosoúhlým stykem — angular contact (`@skf_ks1`)
  - [ ] Válečková — cylindrical roller (`@skf_vl1`)
  - [ ] Jehlová — needle (`@skf_jhl1`)
  - [ ] Soudečková — spherical roller (`@skf_kl-s1`)
  - [ ] Kuželíková — tapered roller (`@skf_kuzl1`)
  - [ ] Axiální kuličková — thrust ball (`@skf_akul1`)
  - [ ] Axiální válečková — thrust cylindrical roller (`@skf_avl1`)
  - [ ] Axiální jehlová — thrust needle (`@skf_ajl1`)
  - [ ] Axiální soudečková — thrust spherical roller (`@skf_asl1`)
  - [ ] Valivá tělíska — rolling elements (`@skf_valte`)
  - [ ] Příslušenství — accessories (`@skf_pri`)

## 2. 3D menus (cfg/menu3.cz)
- Soubor — File
  - [x] Otevřít/Nový    Tab — Open/New (`vyv`) TRIED, see section 5
  - [ ] Otevřít další — Open another (`dvy`)
  - [ ] Změna výkresu — Switch drawing (`_zvy`)
  - [ ] Zavřít — Close (`kvy`)
  - [ ] Uložit       Ctrl+S — Save (`ulo`) partly, see section 5
  - [ ] Uložit jako — Save as (`ulj`) partly, see section 5
  - [ ] Uložit část — Save part (`uca`)
  - [ ] Připojit výkres — Attach (merge) a drawing (`vca`)
  - [ ] Konec — Quit (`kon`)
- Menu — Menu (all drawing and editing commands)
  - Modelování obecně — general modelling
    - [ ] Rotace profilu — solid of revolution (`rp3`)
    - [ ] Vytažení profilu — extruded profile (`ep3`)
    - [ ] Neúplná rotace — revolve less than 360 (`rpr`)
    - [ ] Komolý jehlan — pyramid (`jeh`)
    - [ ] Šroubová plocha — screw surface (development) (`srb`)
    - [ ] Rotační přechod profilů — rotational transition (development) (`rop`)
  - Základní objemy — basic solids
    - [ ] Hranol — 3D box (`3hr`)
    - [ ] Válec — 3D cylinder (`3va`) partly, see section 5
    - [ ] Komolý jehlan — 3D truncated pyramid (`3kj`)
    - [ ] Kužel — 3D cone (`3ku`)
    - [ ] Přechodka obdelník - kružnice — rectangle-to-circle transition (development) (`prch`)
    - [ ] Trubka — 3D tube (`3tr`)
    - [ ] Kuželová trubka — 3D conical tube (`3kt`)
    - [ ] Koleno trubka — 3D pipe elbow (`3ko`)
    - [ ] Koleno plné — solid elbow (`3kp`)
  - Sestavy — assemblies
    - [ ] Definice importu — assembly import definition (`ase`)
    - [ ] Zrušit jeden import — cancel insertion (`asi`)
    - [ ] Definice exportu — assembly export definition (`asd`)
    - [ ] Zrušit jeden export — cancel assembly export (`asz`)
    - [ ] Zrušit všechny importy — remove all imports (`zai`)
    - [ ] Přeměnit export — redefine export element (`asp`)
    - [ ] Další výkres ze sestavy — edit as next assembly part (`asa`)
    - [ ] Regenerace vazeb sestavy — regenerate all constraints (`rga`)
    - [ ] Nastavení komunikace v sestavě — assembly communication (`ask`)
  - Odebírání objemu — removing volume
    - [ ] Díra — 3D flat-bottomed hole (`3di`)
    - [ ] Frézování — 3D milling (`3fr`)
    - [ ] Drážka — 3D end-mill slot (`3ds`)
    - [ ] Zaoblení hran — 3D edge fillet (`zh3`)
    - [ ] Sražení hran — 3D edge chamfer (`sh3`)
  - Editace — Editing
    - [ ] 3D skupiny těles — 3D groups (`3sk`)
    - [ ] Mazání — Erase (`mp3`)
    - [ ] Transformace a kopírování — transform solids (`tte`)
    - [ ] Zrcadlení — mirror solids (`zrc3`)
    - [ ] Zvětšení — scale solids (`zve3`)
    - [ ] Zrušení identických vazeb — remove identical constraints (`ziv`)
    - [ ] Zneviditelnění — Hide (`zn3`)
    - [ ] Zviditelnění — Unhide (`zv3`)
    - [ ] Změna tvaru — modify solids (`mte`)
    - [ ] Změna barvy — 3D colour (`nb3`)
  - Booleovské stromy — Boolean trees
    - [ ] Rozdíl těles — subtract solids (`rte`)
    - [ ] Rozdíl se zachováním — subtract keeping tool (`rtz`)
    - [ ] Součet těles — union solids (`spt`)
    - [ ] Rozbití stromu — break Boolean tree (`rbs`)
    - [ ] Směrový rozdíl — subtract solids (`sro`)
    - [ ] Směrový rozdíl se zachováním — subtract keeping (`sroz`)
    - [ ] Směrový součet — union solids (`sso`)
  - Kontrola — Check/query
    - [ ] Údaje o tělese — 3D item data (`pol3`)
    - [ ] Vzdálenost — 3D distance (`vz3`)
    - [ ] Souřadnice — typed coordinates (`so3`)
    - [ ] Bod - rovina — 3D distance point-plane (`br3`)
    - [ ] Bod - válec — 3D distance point-cylinder (`bv3`)
    - [ ] Vzdálenost mezi tělesy — distance between two solids (`vzt`)
    - [ ] Úhel dvou rovin — angle of flat faces (`uhr`)
    - [ ] Rozměr válce — cylinder dimensions (`rov`)
    - [ ] Počet 3D položek a 2D vazeb — repair 3D (`rep3`)
    - [ ] Test HW — hardware/OS speed test (`test`)
    - [ ] Statistika 3D — 3D statistics (`stat`)
  - Kolize — interference
    - [ ] Kontrola celé sestavy — assembly interference (`kos`)
    - [ ] Kontrola, výběr nekontrolován — interference, pick unchecked (`kosn`)
    - [ ] Kontrola, jen výběr kontrolován — interference, only picked checked (`kosv`)
    - [ ] Kontrola, jen výběr mezi sebou — interference, only among picked (`koss`)
    - [ ] Kolize těles — solid interference (`klz`)
    - [ ] Opakovaná kolize                F11 — repeated interference check (`klzo`)
    - [ ] Jen zobrazit výsledek kontroly — only show check result (`_klzz`)
  - Výpočty těles — solid calculations
    - [ ] Objem, hmotnost a těžiště těles — solid volume (`obj`)
    - [ ] Povrch těles — solid surface area (`pvt`)
    - [ ] Moment setrvačnosti — moment of inertia about an axis (`mso`)
  - [ ] Rozviny povrchu — surface development (`rzv`)
  - Výstup do 2D a řezy 3D — output to 2D and 3D sections
    - [ ] Export ze 3D do 2D — export 3D to 2D (`e32`)
    - [ ] Reexport ze 3D do 2D — re-export to drawing (`r32`)
    - [ ] Zrušit všechny reexporty — cancel all re-exports (`zrv`)
    - [ ] Zrušit vybraný reexport — cancel a chosen re-export (`zre`)
    - [ ] Řez 3D — sections (cut views) (`rez`)
  - Kusovník a atributy těles — parts list and solid attributes
    - [ ] Zadání a editace atributů — edit 3D attributes (`eda3`)
    - [ ] Tvorba archivu (kusovníku) — archive from 3D (`exa3`)
    - [ ] Hromadná změna atributů — bulk attribute change (`hzt`)
    - [ ] Zadání atributů z výběru — edit 3D from selection (`eav`)
    - [ ] Kontrola všech těles — assign attributes to all solids (`zav`)
  - [ ] Ven                Esc — Leave (Esc) (`esc`)
- Pohled — View
  - Základní pohledy — basic views
    - [ ] Nárys — front view (`_pna`)
    - [ ] Levý bokorys — left side view (`_plb`)
    - [ ] Pravý bokorys — right side view (`_ppb`)
    - [ ] Půdorys — top view (`_ppu`)
    - [ ] Pohled zpět — back view (`_pzp`)
    - [ ] Pohled zespodu — bottom view (`_pze`)
    - [ ] Pohled izo — isometric view (`_piz`)
    - [ ] Natočení pohledu dle plochy — align view to a face (`_rpn`)
  - Rotace kolem os — rotate about axes
    - [ ] Kolem x o 90 — rotate 90 about X (`_x90`)
    - [ ] Kolem x o 180 — rotate 180 about X (`_x180`)
    - [ ] Kolem x o -90 — rotate 270 about X (`_x270`)
    - [ ] Kolem y o 90 — rotate 90 about Y (`_y90`)
    - [ ] Kolem y o 180 — rotate 180 about Y (`_y180`)
    - [ ] Kolem y o -90 — rotate 270 about Y (`_y270`)
  - [ ] Rotace  Ctrl+Shift+výb.tl.myši — partial view rotation (`_crp`)
  - [ ] ZOOM         Shift+výb.tl.myši — dynamic zoom (`_zdy`)
  - [ ] PAN           Ctrl+výb.tl.myši — pan (`_pan`)
  - [ ] Undo pohled — previous zoom (`_zpr`)
  - [ ] Redo pohled — zoom redo (3D) (`_zrd`)
  - [ ] Výřez — zoom window (`_vyr`)
  - [x] Vše — zoom all (`_zau`) TRIED, see section 5
  - [ ] Pohled Stín / Drát — toggle 3D display (`_p3dz`)
- Snap — Snap
  - [ ] Střední bod           M — midpoint (key `}M+`)
  - [ ] Koncový bod           E — end point (key `}E+`)
  - [ ] Střed oblouku         @ — arc centre (key `}@+`)
  - [ ] Střed křivky proniku  C — centre of intersection curve (key `}C+`)
  - [ ] Nejbližší             O — nearest (key `}O+ `)
  - [ ] Souřadnice            K — typed coordinates (key `}K-`)
  - [ ] Dx Dy Dz              D — relative dx,dy,dz (key `}D-`)
  - [ ] Od bodu               G — from a point (key `}G-`)
  - [ ] Mezi body             B — between points (key `}B-`)
  - [ ] Referenční bod        P — reference point (key `}P-`)
- Výběr — Selection
  - [ ] Ze stromu vše          T — all from tree (key `{T `)
  - [ ] Celý modelový prostor  A — whole model space (key `{A `)
  - [ ] Ze stromu jednotlivě   S — from tree singly (key `{S `)
  - [ ] Ze stromu podmnožiny   B — from tree by subset (key `{B `)
  - [ ] Podmožiny s rozdíly    N — subsets with differences (key `{N`)
  - [ ] Výřez kompletně uvnitř R — window, completely inside (key `{R`)
  - [ ] Výřez uvnitř           I — window inside (key `{I`)
  - [ ] Výřez venku            U — window outside (key `{U`)
  - [ ] Výřez kompletně venku  O — window completely outside (key `{O`)
  - [ ] Definované skupiny     W — defined groups (key `{W`)
  - [ ] Jméno nebo atributy    E — by name or attributes (key `{E`)
- Knihovny — Libraries (standard parts)
  - [ ] Šrouby — screws (`@sby97`)
  - [ ] Podložky — washers (`@podlo97`)
  - [ ] Matice — nuts (`@mp97`)
  - [ ] Kolíky a pera — pins and keys (`@kol97`)
  - [ ] Ložiska ZKL — ZKL bearings (`@loz97`)
  - [ ] Ložiska SKF — SKF bearings (`@skf`)
  - [ ] Válcované profily — rolled sections (`@42-97`)
  - [ ] Kroužky a ostatní — rings and others (`@kro97`)
  - [ ] Příruby — flanges (`@pby`)
- Nastavení — Settings
  - [ ] Tvorba 3D — set 3D solid creation (`n3d`)
  - [ ] Zobrazení 3D — 3D display settings (`_n3z`)
  - [ ] Zachytitelnost skupin — group snappability (`_zzs`)
  - [ ] Viditelnost skupin — group visibility (`_zvs`)
  - [ ] Stínování skupin — group shading (`_zss`)
  - [ ] Stín / drát 3D tělesa — 3D shading (`_zs3`)
  - [ ] Alternativní zobrazení — alternative display (`_alt`)
  - [ ] Střed rotace pohledu auto — view rotation centre (`_srp`)
  - [ ] Střed rotace pohledu určit — interactive rotation centre (`_srpi`)
  - [ ] Rychlost rotace pohledu — dynamic redraw setting (`_ndz`)
  - [ ] 3D izo pohled — set isometric view (`_niz`)
  - [ ] Rotace pohledu klávesami — keyboard view rotation (`n3r`)
  - Nastavení systému — system settings
    - [ ] Barvy — colours (`nba`)
    - [ ] Paleta barev — palette (`npa`)
    - [ ] Cesty souborů — file paths (`ces`)
    - [ ] Zálohování výkresů — drawing backup (`zal`)
    - [ ] Display, kružnice — display, circles (`scr`)
    - [ ] OpenGL — OpenGL (`ngl`)
    - [ ] Typ výřezu výběru položek — selection window type (`n2v`)
    - [x] Kursor, výpis souřadnic — cursor, coordinate read-out (`ape`)
    - [ ] Zvuk — sound (`zvu`)
    - [ ] Vlastnosti oken — window properties (`nwi`)
    - [ ] Velikosti fontu — font sizes (`nfo`)
    - [ ] Poloha panelu editace 3D — 3D edit panel position (`n2e`)
    - [ ] Umístění těles 3D — 3D body placement (`n3l`)
    - [ ] Pohyb myši — mouse movement (`nmy`)
    - [ ] Mapování tlačítek myši — mouse button mapping (`ntv`)
    - [ ] Mapování klávesnice — keyboard mapping (`nkl`)
    - [ ] Autom. vyp. ortho — switch ortho off (`vom`)
    - [ ] Malá a velká písmena — upper/lower case (`zst`)
    - [ ] Uprade menu nové verze — upgrade menus from new version (`upg`)
    - [ ] Editace knihoven — edit libraries (`edt`)
    - [ ] Další nastavení — more settings (`dns`)
  - [ ] Vypsat informace — show information (`_info`)
- [x] Undo — undo (`und`)
- [ ] Redo — redo (`red`)
- Internet — Internet
  - [ ] Domovská stránka — internet: home page (`ind`)
  - [ ] Objednávky systému — internet: orders (`ino`)
  - [ ] Popis novinek — internet: news (`inn`)
  - [ ] Kopie nové verze — internet: download new version (`ini`)
  - [ ] Zaslání připomínek — internet: comments (`inz`)
  - [ ] Časté dotazy — internet: FAQ (`faq`)
  - [ ] Nastavení komunikace — internet settings (`nin`)
- Help — Help
  - [ ] Činnost           F1 — help on current activity (`_hci`)
  - [ ] Komunikace — help on communication (`_hco`)
  - [ ] Manuál — manual (`man`)
  - [ ] Manuál 3D — 3D manual (`man3`)
  - [ ] Manuál zpět   Shift+F1 — manual, go back (`manb`)
  - [ ] Nové — new features (`nov`)
  - [ ] O VariCADu — system information (`infs`)
- [ ] 2D — switch to drawing (2D) space (`2d`)

## 3. Icon bar, 2D (cfg/imenu.cz panel 0: row/column; each button holds a fly-out, first name listed is not necessarily the one shown)
- [ ] row 1 col 1: car (line, free input); sip (arrows); spl (spline); pre (partial section line (broken line)); esp (edit spline); nca (multiline); gra (graph); tan (tangent lines)
- [ ] row 1 col 2: ksb (circle: centre and point); ckr (make full circle from arc); otv (group of holes); tg3 (circle tangent to 3); 2ek (circle tangent to 2 items); eli (ellipse); k2b (circle: radius and 2 points); k3b (circle: 3 points)
- [ ] row 1 col 3: o2b (arc: radius and 2 points); osr (arc: centre, radius, angle); 2er (fillet arc tangent to 2 items); osb (arc: centre, point, angle); ckr (make full circle from arc); obt (arc: radius and point to tangent)
- [ ] row 1 col 4: obd (rectangle); hri (shafts); mno (polygon); ram (drawing frame)
- [ ] row 2 col 1: osyl (linear axes); osyk (circle axes); osy (axes)
- [ ] row 2 col 2: tex (lines of text)
- [ ] row 2 col 3: etx (rewrite text)
- [ ] row 2 col 4: atx (change text attributes); stx (change text width); ztx (justify text); ptx (move a text line); poz (note (text)); vlt (insert text file); vtx (view a text file)
- [ ] row 3 col 1: srrv (section pattern hatching); srr (section hatching); asv (automatic pattern hatching); sra (hatching); srv (pattern hatching); vsv (define/set hatch pattern)
- [ ] row 3 col 2: bod (point, free input); bup (points on segment, by count); buv (points on segment, by distance)
- [ ] row 3 col 3: zhr (fillet edges)
- [ ] row 3 col 4: shr (chamfer edges); roh (make a corner)
- [ ] row 4 col 1: mpo (erase items)
- [ ] row 4 col 2: zvi (unhide items); zne (hide items)
- [ ] row 4 col 3: roz (explode items); rbf (explode font (text to lines))
- [ ] row 4 col 4: dpr (dynamic move and rotate); plo (copy into the plane (array))
- [ ] row 5 col 1: pos (move)
- [ ] row 5 col 2: dpo (dynamic (dragged) move)
- [ ] row 5 col 3: rot (rotate)
- [ ] row 5 col 4: dro (dynamic rotate)
- [ ] row 6 col 1: vsg (cut a segment out of an item)
- [ ] row 6 col 2: ore (trim item by a boundary)
- [ ] row 6 col 3: dhr (split item by a boundary)
- [ ] row 6 col 4: dbo (split item at a point)
- [ ] row 7 col 1: nat (extend item to a boundary)
- [ ] row 7 col 2: pro (stretch); dpt (dynamic stretch)
- [ ] row 7 col 3: ekv (offset (equidistants))
- [ ] row 7 col 4: zrc (mirror)
- [ ] row 8 col 1: dzv (dynamic scale); zve (scale)
- [ ] row 8 col 2: mpe (change pen of items)
- [ ] row 8 col 3: mst (change line style of items)
- [ ] row 8 col 4: mvr (change layer of items)
- [ ] row 9 col 1: mvk (erase all construction lines)
- [ ] row 9 col 4: nvs (layer settings)
- [ ] row 10 col 4: rzv (surface development)
- [ ] row 11 col 1: avr (automatic layer switching)
- [ ] row 11 col 3: zpe (cancel previous 3D export); pr2 (old/new export from 3D); e32 (export 3D to 2D); r32 (re-export to drawing); zre (cancel a chosen re-export); zrv (cancel all re-exports); zpx (change export drawing order)
- [ ] row 11 col 4: pzi (positioning)
- [ ] row 12 col 1: for (drawing format (sheet size))
- [ ] row 12 col 2: pol (item information); sou (query coordinates); vrs (check layer usage)
- [ ] row 12 col 3: vzd (query distance)
- [ ] row 12 col 4: uhe (query angle)
- [ ] row 13 col 1: vbl (insert block); ubl (save block)
- [ ] row 13 col 2: ebl (edit block lines)
- [ ] row 13 col 3: ibl (integrate (create) block)
- [ ] row 13 col 4: eda (edit attribute); eab (edit block name); erb (edit block reference point)
- [ ] row 14 col 1: [panel -0: 2D panel]
- [ ] row 14 col 2: [panel ^13: display pohledy]
- [ ] row 14 col 3: vyr (zoom window)
- [ ] row 14 col 4: zfo (zoom to sheet format)
- [ ] row 15 col 1: [panel -7: 3D ikon menu]
- [ ] row 15 col 2: [panel ^8: panel 3D]
- [ ] row 15 col 3: zpr (previous zoom)
- [ ] row 15 col 4: zau (zoom all)
- [ ] row 16 col 1: [panel -2: kóty]
- [ ] row 16 col 2: [panel ^5: kóty]
- [ ] row 16 col 3: [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]
- [ ] row 16 col 4: poh (bird's-eye view)
- [ ] row 17 col 1: [panel -1: konstr. čáry]
- [ ] row 17 col 2: [panel ^4: konstrukční č.]
- [ ] row 17 col 3: dvy (open another drawing)
- [ ] row 17 col 4: vyv (open/new); uca (save part)
- [ ] row 18 col 1: [panel -3: vstup a výstup]
- [ ] row 18 col 2: [panel ^6: vstup a výstup]
- [ ] row 18 col 3: zvy (switch drawing)
- [ ] row 18 col 4: ulo (save); vca (attach (merge) a drawing)
- [ ] row 19 col 1: [panel %14: panel 3D objemy]
- [ ] row 19 col 2: [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]
- [ ] row 19 col 3: kvy (close drawing)
- [ ] row 19 col 4: kon (quit)

## 4. Other icon panels (imenu.cz)
- [ ] panel 1 "Construction Lines [234] <substitued by 17>": skv (vertical construction line, free); skp (vertical c.l., by increment); ska (vertical c.l., absolute); skt (vertical c.l., tangent); vkv (horizontal construction line, free); vkp (horizontal construction line, by increment); vka (horizontal construction line, absolute); vkt (horizontal construction line, as tangent); 1kv (angle-1 construction line, free); 1kp (angle-1 c.l., increment); 1ka (angle-1 c.l., absolute); 1kt (angle-1 c.l., tangent); 2kv (angle-2 c.l., free); 2kp (angle-2 c.l., increment); 2ka (angle-2 c.l., absolute); 2kt (angle-2 c.l., tangent); m1s (erase one vertical c.l.); mvs (erase all vertical c.l.); m1v (erase one horizontal c.l.); mvv (erase all horizontal c.l.); m11 (erase one angle-1 c.l.); mv1 (erase all angle-1 c.l.); m12 (erase one angle-2 c.l.); mv2 (erase all angle-2 c.l.); mvk (erase all construction lines); 1kn (set angle 1); 2kn (set angle 2); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vzd (query distance); uhe (query angle); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); eab (edit block name); erb (edit block reference point); eda (edit attribute); [panel -0: 2D panel]; [panel ^13: display pohledy]; vyr (zoom window); zfo (zoom to sheet format); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; zpr (previous zoom); zau (zoom all); [panel -2: kóty]; [panel ^5: kóty]; [panel ^10: kreslení]; [panel ^11: editace]; [panel ^12: text]; poh (bird's-eye view); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; dvy (open another drawing); vyv (open/new); uca (save part); [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; zvy (switch drawing); ulo (save); vca (attach (merge) a drawing); [panel %14: panel 3D objemy]; [panel ^15: panel sestavy 3D]; [panel ^9: display 3D]; kvy (close drawing); kon (quit)
- [ ] panel 2 "Dimensions [235] <substitued by 18>": kho (horizontal dimension); khr (horizontal chain dims); khz (horizontal dims from a baseline); hrz (horizontal chain-baseline dims); kve (vertical dimension); kvr (vertical chain dims); kvz (vertical baseline dims); vrz (vertical chain-baseline dims); ksi (oblique (aligned) dimension); skr (oblique chain dims); skz (oblique baseline dims); srz (oblique chain-baseline dims); kuh (angle dimension); kdr (surface roughness symbol); kra (radius dimension); kdi (diameter dimension); khd (horizontal diameter (D) dim); kvd (vertical D dim); ksd (oblique D dim); hza (horizontal thread dim); vza (vertical thread dim); sza (oblique thread dim); dza (thread diameter dim); eko (edit dimensions); ekt (rewrite dimension and tolerance); pkt (move dimension text); spr (arrow parameters); kpr (dimension parameters); mpo (erase items); roz (explode items); sip (arrows); etx (rewrite text); car (line, free input); atx (change text attributes); ksv (weld symbols); ktp (form and position tolerances); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vzd (query distance); uhe (query angle); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); eab (edit block name); erb (edit block reference point); eda (edit attribute); [panel -0: 2D panel]; [panel ^13: display pohledy]; vyr (zoom window); zfo (zoom to sheet format); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; zpr (previous zoom); zau (zoom all); [panel -2: kóty]; [panel ^5: kóty]; [panel ^10: kreslení]; [panel ^11: editace]; [panel ^12: text]; poh (bird's-eye view); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; dvy (open another drawing); vyv (open/new); uca (save part); [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; zvy (switch drawing); ulo (save); vca (attach (merge) a drawing); [panel %14: panel 3D objemy]; [panel ^15: panel sestavy 3D]; [panel ^9: display 3D]; kvy (close drawing); kon (quit)
- [ ] panel 3 "Input & Output [236] <substitued by 19>": vyv (open/new); ulo (save); uca (save part); vca (attach (merge) a drawing); vkr (browse drawings); xpr (print (VariCAD drivers, Unix style)); wpr (print (Windows printers)); wps (print to the default Windows printer); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); erb (edit block reference point); eda (edit attribute); zin (fill in title block); gzi (graphic entry of information); vls (insert symbol); vsy (create symbol); akn (activate symbol library); arc (archive); ama (masks for archive and attributes); tkm (mask for archive - title block transfer); pri (title-block mask); vyi (erase title-block data); vin (list title-block information); exa (extract block attributes (parts list)); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vzd (query distance); uhe (query angle); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); eab (edit block name); erb (edit block reference point); eda (edit attribute); [panel -0: 2D panel]; [panel ^13: display pohledy]; vyr (zoom window); zfo (zoom to sheet format); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; zpr (previous zoom); zau (zoom all); [panel -2: kóty]; [panel ^5: kóty]; [panel ^10: kreslení]; [panel ^11: editace]; [panel ^12: text]; poh (bird's-eye view); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; dvy (open another drawing); vyv (open/new); uca (save part); [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; zvy (switch drawing); ulo (save); vca (attach (merge) a drawing); [panel %14: panel 3D objemy]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; kvy (close drawing); kon (quit)
- [ ] panel 4 "F Construction Lines [384]": skv (vertical construction line, free); skp (vertical c.l., by increment); ska (vertical c.l., absolute); skt (vertical c.l., tangent); vkv (horizontal construction line, free); vkp (horizontal construction line, by increment); vka (horizontal construction line, absolute); vkt (horizontal construction line, as tangent); 1kv (angle-1 construction line, free); 1kp (angle-1 c.l., increment); 1ka (angle-1 c.l., absolute); 1kt (angle-1 c.l., tangent); 2kv (angle-2 c.l., free); 2kp (angle-2 c.l., increment); 2ka (angle-2 c.l., absolute); 2kt (angle-2 c.l., tangent); m1s (erase one vertical c.l.); mvs (erase all vertical c.l.); m1v (erase one horizontal c.l.); mvv (erase all horizontal c.l.); m11 (erase one angle-1 c.l.); mv1 (erase all angle-1 c.l.); m12 (erase one angle-2 c.l.); mv2 (erase all angle-2 c.l.); mvk (erase all construction lines); 1kn (set angle 1); 2kn (set angle 2)
- [ ] panel 5 "F Dimensions [386]": kho (horizontal dimension); khr (horizontal chain dims); khz (horizontal dims from a baseline); hrz (horizontal chain-baseline dims); kve (vertical dimension); kvr (vertical chain dims); kvz (vertical baseline dims); vrz (vertical chain-baseline dims); ksi (oblique (aligned) dimension); skr (oblique chain dims); skz (oblique baseline dims); srz (oblique chain-baseline dims); kuh (angle dimension); kdr (surface roughness symbol); kra (radius dimension); kdi (diameter dimension); khd (horizontal diameter (D) dim); kvd (vertical D dim); ksd (oblique D dim); hza (horizontal thread dim); vza (vertical thread dim); sza (oblique thread dim); dza (thread diameter dim); eko (edit dimensions); ekt (rewrite dimension and tolerance); pkt (move dimension text)
- [ ] panel 6 "F Input & Output [388]": vyv (open/new); ulo (save); dvy (open another drawing); uca (save part); vca (attach (merge) a drawing); vkr (browse drawings); xpr (print (VariCAD drivers, Unix style)); wpr (print (Windows printers)); wps (print to the default Windows printer); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); erb (edit block reference point); eda (edit attribute); vls (insert symbol); akn (activate symbol library); vsy (create symbol); arc (archive); ama (masks for archive and attributes); tkm (mask for archive - title block transfer); zin (fill in title block); vyi (erase title-block data); pri (title-block mask); gzi (graphic entry of information); vin (list title-block information); exa (extract block attributes (parts list)); for (drawing format (sheet size))
- [ ] panel 7 "3D [399] <substitued by 20>": 3hr (3D box); 3va (3D cylinder); 3ko (3D pipe elbow); 3kj (3D truncated pyramid); 3tr (3D tube); 3ku (3D cone); 3kt (3D conical tube); jeh (pyramid); srb (screw surface (development)); prch (rectangle-to-circle transition (development)); rop (rotational transition (development)); rp3 (solid of revolution); rpr (revolve less than 360); ep3 (extruded profile); spt (union solids); rte (subtract solids); rtz (subtract keeping tool); 3fr (3D milling); sso (union solids); sro (subtract solids); sroz (subtract keeping); 3di (3D flat-bottomed hole); 3ds (3D end-mill slot); zh3 (3D edge fillet); sh3 (3D edge chamfer); mte (modify solids); tte (transform solids); mp3 (erase 3D); rbs (break Boolean tree); ziv (remove identical constraints); ase (assembly import definition); asi (cancel insertion); asz (cancel assembly export); rga (regenerate all constraints); asd (assembly export definition); asa (edit as next assembly part); ask (assembly communication); zai (remove all imports); asp (redefine export element); exa3 (archive from 3D); hzt (bulk attribute change); eda3 (edit 3D attributes); zav (assign attributes to all solids); eav (edit 3D from selection); zrc3 (mirror solids); zve3 (scale solids); rez (sections (cut views)); pol3 (3D item data); stat (3D statistics); rzv (surface development); kos (assembly interference); koss (interference, only among picked); klzz (show interference); kosn (interference, pick unchecked); kosv (interference, only picked checked); klz (solid interference); klzo (repeated interference check); obj (solid volume); pvt (solid surface area); mso (moment of inertia about an axis); zzs (group snappability); nb3 (3D colour); zv3 (unhide solid); zn3 (hide solid); zvs (group visibility); 3sk (3D groups); zs3 (3D shading); p3dz (toggle 3D display); alt (alternative display); zss (group shading); rpn (view along a normal); zpr (previous zoom); pze (bottom view); zrd (zoom redo (3D)); rov (cylinder dimensions); br3 (3D distance point-plane); so3 (3D coordinates); uhr (angle of flat faces); vz3 (3D distance); bv3 (3D distance point-cylinder); vzt (distance between two solids); ppb (right side view); pna (front view); plb (left side view); pzp (back view); srp (view rotation centre); ppu (top view); srpi (interactive rotation centre); pdc (view to origin); [panel -0: 2D panel]; [panel ^13: display pohledy]; vyr (zoom window); zau (zoom all); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; piz (isometric view); rtp (rotate view); crp (partial view rotation); psp (pan view); y90 (rotate 90 about Y); y270 (rotate 270 about Y); x180 (rotate 180 about X); x90 (rotate 90 about X); x270 (rotate 270 about X); y180 (rotate 180 about Y); [panel -2: kóty]; [panel ^5: kóty]; [panel ^10: kreslení]; [panel ^11: editace]; [panel ^12: text]; r32 (re-export to drawing); e32 (export 3D to 2D); zre (cancel a chosen re-export); zrv (cancel all re-exports); zpe (cancel previous 3D export); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; dvy (open another drawing); vyv (open/new); uca (save part); [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; zvy (switch drawing); ulo (save); vca (attach (merge) a drawing); [panel %14: panel 3D objemy]; [panel ^15: panel sestavy 3D]; [panel ^9: display 3D]; kvy (close drawing); kon (quit)
- [ ] panel 8 "F 3D [396]": mte (modify solids); tte (transform solids); mp3 (erase 3D); zv3 (unhide solid); zn3 (hide solid); rbs (break Boolean tree); srp (view rotation centre); vz3 (3D distance); so3 (3D coordinates); e32 (export 3D to 2D); r32 (re-export to drawing); nb3 (3D colour); klz (solid interference); klzo (repeated interference check); zh3 (3D edge fillet); obj (solid volume)
- [ ] panel 9 "F 3D Display [398]": zpr (previous zoom); y90 (rotate 90 about Y); y180 (rotate 180 about Y); y270 (rotate 270 about Y); plb (left side view); pna (front view); ppb (right side view); zrd (zoom redo (3D)); x90 (rotate 90 about X); x180 (rotate 180 about X); x270 (rotate 270 about X); ppu (top view); srp (view rotation centre); pze (bottom view)
- [ ] panel 10 "F 2D Drafting [394]": vzd (query distance); car (line, free input); obd (rectangle); hri (shafts); mno (polygon); osy (axes); nca (multiline); ksb (circle: centre and point); k2b (circle: radius and 2 points); k3b (circle: 3 points); osb (arc: centre, point, angle); osr (arc: centre, radius, angle); 2ek (circle tangent to 2 items); o2b (arc: radius and 2 points); obt (arc: radius and point to tangent); ckr (make full circle from arc); eli (ellipse); 2er (fillet arc tangent to 2 items); srv (pattern hatching); asv (automatic pattern hatching); tex (lines of text); poz (note (text))
- [ ] panel 11 "F 2D Edit [404]": vzd (query distance); mpo (erase items); zvi (unhide items); zne (hide items); roz (explode items); zhr (fillet edges); shr (chamfer edges); roh (make a corner); dro (dynamic rotate); dpo (dynamic (dragged) move); dpr (dynamic move and rotate); rot (rotate); pos (move); plo (copy into the plane (array)); vsg (cut a segment out of an item); ore (trim item by a boundary); nat (extend item to a boundary); dpt (dynamic stretch); dbo (split item at a point); dhr (split item by a boundary); dzv (dynamic scale); zve (scale); zrc (mirror); ekv (offset (equidistants)); pre (partial section line (broken line)); etx (rewrite text); mpe (change pen of items); mst (change line style of items); mvr (change layer of items)
- [ ] panel 12 "F Text [406]": tex (lines of text); poz (note (text)); vlt (insert text file); etx (rewrite text); stx (change text width); atx (change text attributes); ptx (move a text line); ztx (justify text); vtx (view a text file); rbf (explode font (text to lines))
- [ ] panel 13 "F Display [393]": vv1 (recall view 1); vv2 (recall view 2); vv3 (recall view 3); vv4 (recall view 4); vv5 (recall view 5); vv6 (recall view 6); vv7 (recall view 7); vv8 (recall view 8); uv1 (save view 1); uv2 (save view 2); uv3 (save view 3); uv4 (save view 4); uv5 (save view 5); uv6 (save view 6); uv7 (save view 7); uv8 (save view 8)
- [ ] panel 14 "F 3D Volumes [397] <substitued by 21>": rp3 (solid of revolution); ep3 (extruded profile); jeh (pyramid); rpr (revolve less than 360); 3hr (3D box); 3va (3D cylinder); 3ko (3D pipe elbow); 3kj (3D truncated pyramid); 3ku (3D cone); 3tr (3D tube); 3kt (3D conical tube); prch (rectangle-to-circle transition (development)); srb (screw surface (development)); rop (rotational transition (development)); 3fr (3D milling); 3di (3D flat-bottomed hole); 3ds (3D end-mill slot); spt (union solids); rte (subtract solids); rtz (subtract keeping tool)
- [ ] panel 15 "F Assembly [392]": ase (assembly import definition); asi (cancel insertion); asd (assembly export definition); asz (cancel assembly export); zai (remove all imports); asp (redefine export element); asa (edit as next assembly part); rga (regenerate all constraints); ask (assembly communication)
- [ ] panel 16 "%S0 - 2D [233] <substitution for 0>": car (line, free input); sip (arrows); spl (spline); pre (partial section line (broken line)); esp (edit spline); nca (multiline); gra (graph); tan (tangent lines); ksb (circle: centre and point); ckr (make full circle from arc); otv (group of holes); tg3 (circle tangent to 3); 2ek (circle tangent to 2 items); eli (ellipse); k2b (circle: radius and 2 points); k3b (circle: 3 points); o2b (arc: radius and 2 points); osr (arc: centre, radius, angle); 2er (fillet arc tangent to 2 items); osb (arc: centre, point, angle); ckr (make full circle from arc); obt (arc: radius and point to tangent); hri (shafts); mno (polygon); obd (rectangle); ram (drawing frame); osyl (linear axes); osyk (circle axes); osy (axes); srr (section hatching); asv (automatic pattern hatching); sra (hatching); srv (pattern hatching); srrv (section pattern hatching); vsv (define/set hatch pattern); bod (point, free input); bup (points on segment, by count); buv (points on segment, by distance); tex (lines of text); etx (rewrite text); atx (change text attributes); stx (change text width); ztx (justify text); ptx (move a text line); poz (note (text)); vlt (insert text file); vtx (view a text file); mpo (erase items); zvi (unhide items); zne (hide items); roz (explode items); rbf (explode font (text to lines)); zhr (fillet edges); shr (chamfer edges); roh (make a corner); pos (move); dpo (dynamic (dragged) move); rot (rotate); dro (dynamic rotate); dpr (dynamic move and rotate); plo (copy into the plane (array)); vsg (cut a segment out of an item); ore (trim item by a boundary); dhr (split item by a boundary); dbo (split item at a point); nat (extend item to a boundary); pro (stretch); dpt (dynamic stretch); ekv (offset (equidistants)); zrc (mirror); dzv (dynamic scale); zve (scale); mpe (change pen of items); mvk (erase all construction lines); mst (change line style of items); mvr (change layer of items); nvs (layer settings); rzv (surface development); avr (automatic layer switching); zpe (cancel previous 3D export); pr2 (old/new export from 3D); e32 (export 3D to 2D); r32 (re-export to drawing); zre (cancel a chosen re-export); zrv (cancel all re-exports); zpx (change export drawing order); pzi (positioning); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vbl (insert block); ubl (save block); eda (edit attribute); eab (edit block name); erb (edit block reference point); ibl (integrate (create) block); ebl (edit block lines); vzd (query distance); uhe (query angle); [panel -0: 2D panel]; [panel ^13: display pohledy]; [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; vyr (zoom window); poh (bird's-eye view); zfo (zoom to sheet format); zpr (previous zoom); zau (zoom all); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; [panel %14: panel 3D objemy]; zvy (switch drawing); vyv (open/new); uca (save part); [panel -2: kóty]; [panel ^5: kóty]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; dvy (open another drawing); ulo (save); vca (attach (merge) a drawing); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]; kvy (close drawing); kon (quit)
- [ ] panel 17 "%S1 - Construction Lines [234] <substitution for 1>": skv (vertical construction line, free); skp (vertical c.l., by increment); ska (vertical c.l., absolute); skt (vertical c.l., tangent); vkv (horizontal construction line, free); vkp (horizontal construction line, by increment); vka (horizontal construction line, absolute); vkt (horizontal construction line, as tangent); 1kv (angle-1 construction line, free); 1kp (angle-1 c.l., increment); 1ka (angle-1 c.l., absolute); 1kt (angle-1 c.l., tangent); 2kv (angle-2 c.l., free); 2kp (angle-2 c.l., increment); 2ka (angle-2 c.l., absolute); 2kt (angle-2 c.l., tangent); m1s (erase one vertical c.l.); mvs (erase all vertical c.l.); m1v (erase one horizontal c.l.); mvv (erase all horizontal c.l.); m11 (erase one angle-1 c.l.); mv1 (erase all angle-1 c.l.); m12 (erase one angle-2 c.l.); mv2 (erase all angle-2 c.l.); mvk (erase all construction lines); 1kn (set angle 1); 2kn (set angle 2); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vbl (insert block); ubl (save block); eda (edit attribute); eab (edit block name); erb (edit block reference point); ibl (integrate (create) block); ebl (edit block lines); vzd (query distance); uhe (query angle); [panel -0: 2D panel]; [panel ^13: display pohledy]; [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; vyr (zoom window); poh (bird's-eye view); zfo (zoom to sheet format); zpr (previous zoom); zau (zoom all); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; [panel %14: panel 3D objemy]; zvy (switch drawing); vyv (open/new); uca (save part); [panel -2: kóty]; [panel ^5: kóty]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; dvy (open another drawing); ulo (save); vca (attach (merge) a drawing); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]; kvy (close drawing); kon (quit)
- [ ] panel 18 "%S2 - Dimensions [235]  <substitution for 2>": kho (horizontal dimension); khr (horizontal chain dims); khz (horizontal dims from a baseline); hrz (horizontal chain-baseline dims); kve (vertical dimension); kvr (vertical chain dims); kvz (vertical baseline dims); vrz (vertical chain-baseline dims); ksi (oblique (aligned) dimension); skr (oblique chain dims); skz (oblique baseline dims); srz (oblique chain-baseline dims); kdi (diameter dimension); kuh (angle dimension); kdr (surface roughness symbol); kra (radius dimension); khd (horizontal diameter (D) dim); kvd (vertical D dim); ksd (oblique D dim); hza (horizontal thread dim); vza (vertical thread dim); sza (oblique thread dim); dza (thread diameter dim); eko (edit dimensions); ekt (rewrite dimension and tolerance); pkt (move dimension text); spr (arrow parameters); kpr (dimension parameters); mpo (erase items); roz (explode items); sip (arrows); car (line, free input); etx (rewrite text); ksv (weld symbols); ktp (form and position tolerances); atx (change text attributes); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vbl (insert block); ubl (save block); eda (edit attribute); eab (edit block name); erb (edit block reference point); ibl (integrate (create) block); ebl (edit block lines); vzd (query distance); uhe (query angle); [panel -0: 2D panel]; [panel ^13: display pohledy]; [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; vyr (zoom window); poh (bird's-eye view); zfo (zoom to sheet format); zpr (previous zoom); zau (zoom all); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; [panel %14: panel 3D objemy]; zvy (switch drawing); vyv (open/new); uca (save part); [panel -2: kóty]; [panel ^5: kóty]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; dvy (open another drawing); ulo (save); vca (attach (merge) a drawing); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]; kvy (close drawing); kon (quit)
- [ ] panel 19 "%S3 - Input & Output [236] <substitution for 3>": vyv (open/new); ulo (save); uca (save part); vca (attach (merge) a drawing); vkr (browse drawings); xpr (print (VariCAD drivers, Unix style)); wpr (print (Windows printers)); wps (print to the default Windows printer); vbl (insert block); ubl (save block); ebl (edit block lines); ibl (integrate (create) block); erb (edit block reference point); eda (edit attribute); zin (fill in title block); gzi (graphic entry of information); vls (insert symbol); vsy (create symbol); akn (activate symbol library); arc (archive); ama (masks for archive and attributes); tkm (mask for archive - title block transfer); pri (title-block mask); vyi (erase title-block data); vin (list title-block information); exa (extract block attributes (parts list)); for (drawing format (sheet size)); pol (item information); sou (query coordinates); vrs (check layer usage); vbl (insert block); ubl (save block); eda (edit attribute); eab (edit block name); erb (edit block reference point); ibl (integrate (create) block); ebl (edit block lines); vzd (query distance); uhe (query angle); [panel -0: 2D panel]; [panel ^13: display pohledy]; [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; vyr (zoom window); poh (bird's-eye view); zfo (zoom to sheet format); zpr (previous zoom); zau (zoom all); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; [panel %14: panel 3D objemy]; zvy (switch drawing); vyv (open/new); uca (save part); [panel -2: kóty]; [panel ^5: kóty]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; dvy (open another drawing); ulo (save); vca (attach (merge) a drawing); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]; kvy (close drawing); kon (quit)
- [ ] panel 20 "%S7 - 3D [399] <substitution for 7>": 3hr (3D box); 3va (3D cylinder); 3kj (3D truncated pyramid); 3tr (3D tube); 3ku (3D cone); 3ko (3D pipe elbow); 3kt (3D conical tube); jeh (pyramid); srb (screw surface (development)); prch (rectangle-to-circle transition (development)); rop (rotational transition (development)); rp3 (solid of revolution); rpr (revolve less than 360); ep3 (extruded profile); 3fr (3D milling); spt (union solids); rte (subtract solids); rtz (subtract keeping tool); sso (union solids); 3di (3D flat-bottomed hole); 3ds (3D end-mill slot); tte (transform solids); sro (subtract solids); sroz (subtract keeping); mte (modify solids); zh3 (3D edge fillet); sh3 (3D edge chamfer); mp3 (erase 3D); rbs (break Boolean tree); ziv (remove identical constraints); ase (assembly import definition); asi (cancel insertion); asz (cancel assembly export); rga (regenerate all constraints); asd (assembly export definition); asa (edit as next assembly part); ask (assembly communication); zai (remove all imports); asp (redefine export element); eda3 (edit 3D attributes); exa3 (archive from 3D); zav (assign attributes to all solids); hzt (bulk attribute change); eav (edit 3D from selection); zrc3 (mirror solids); zve3 (scale solids); rez (sections (cut views)); pol3 (3D item data); stat (3D statistics); rzv (surface development); zvs (group visibility); zzs (group snappability); zss (group shading); 3sk (3D groups); nb3 (3D colour); kos (assembly interference); klzz (show interference); kosn (interference, pick unchecked); kosv (interference, only picked checked); koss (interference, only among picked); klz (solid interference); klzo (repeated interference check); obj (solid volume); pvt (solid surface area); mso (moment of inertia about an axis); zv3 (unhide solid); zn3 (hide solid); p3dz (toggle 3D display); zs3 (3D shading); zrd (zoom redo (3D)); pze (bottom view); zpr (previous zoom); rpn (view along a normal); alt (alternative display); ppb (right side view); pna (front view); plb (left side view); pzp (back view); so3 (3D coordinates); rov (cylinder dimensions); br3 (3D distance point-plane); vz3 (3D distance); bv3 (3D distance point-cylinder); uhr (angle of flat faces); vzt (distance between two solids); srp (view rotation centre); ppu (top view); srpi (interactive rotation centre); pdc (view to origin); y90 (rotate 90 about Y); y270 (rotate 270 about Y); x180 (rotate 180 about X); x90 (rotate 90 about X); x270 (rotate 270 about X); y180 (rotate 180 about Y); [panel -0: 2D panel]; [panel ^13: display pohledy]; [panel -3: vstup a výstup]; [panel ^6: vstup a výstup]; r32 (re-export to drawing); e32 (export 3D to 2D); zre (cancel a chosen re-export); zrv (cancel all re-exports); zpe (cancel previous 3D export); [panel -7: 3D ikon menu]; [panel ^8: panel 3D]; [panel %14: panel 3D objemy]; zvy (switch drawing); vyv (open/new); uca (save part); [panel -2: kóty]; [panel ^5: kóty]; [panel ^9: display 3D]; [panel ^15: panel sestavy 3D]; dvy (open another drawing); ulo (save); vca (attach (merge) a drawing); [panel -1: konstr. čáry]; [panel ^4: konstrukční č.]; [panel ^10: kreslení]; [panel ^12: text]; [panel ^11: editace]; kvy (close drawing); kon (quit)
- [ ] panel 21 "%S14 - F 3D Volumes [397] <substitution for 14>": rp3 (solid of revolution); ep3 (extruded profile); jeh (pyramid); rpr (revolve less than 360); 3hr (3D box); 3va (3D cylinder); 3ko (3D pipe elbow); 3kj (3D truncated pyramid); 3ku (3D cone); 3tr (3D tube); 3kt (3D conical tube); prch (rectangle-to-circle transition (development)); srb (screw surface (development)); rop (rotational transition (development)); 3fr (3D milling); 3di (3D flat-bottomed hole); 3ds (3D end-mill slot); spt (union solids); rte (subtract solids); rtz (subtract keeping tool); zh3 (3D edge fillet)
- [ ] panel 22 "3D edit 2D Profile <sys NT>": car (line, free input); nca (multiline); tan (tangent lines); ksb (circle: centre and point); tg3 (circle tangent to 3); 2ek (circle tangent to 2 items); ckr (make full circle from arc); eli (ellipse); k2b (circle: radius and 2 points); k3b (circle: 3 points); 2er (fillet arc tangent to 2 items); osr (arc: centre, radius, angle); osb (arc: centre, point, angle); o2b (arc: radius and 2 points); ckr (make full circle from arc); obt (arc: radius and point to tangent); obd (rectangle); hri (shafts); mno (polygon); spl (spline); esp (edit spline); bod (point, free input); bup (points on segment, by count); buv (points on segment, by distance); zhr (fillet edges); shr (chamfer edges); roh (make a corner); mpo (erase items); zne (hide items); zvi (unhide items); roz (explode items); rbf (explode font (text to lines)); dpr (dynamic move and rotate); plo (copy into the plane (array)); pos (move); dpo (dynamic (dragged) move); rot (rotate); dro (dynamic rotate); vsg (cut a segment out of an item); ore (trim item by a boundary); dhr (split item by a boundary); dbo (split item at a point); nat (extend item to a boundary); pro (stretch); dpt (dynamic stretch); ekv (offset (equidistants)); zrc (mirror); dzv (dynamic scale); zve (scale); mpe (change pen of items); mvr (change layer of items); mte (modify solids)
- [ ] panel 23 "3D edit 2D Profile <sys Unix>": car (line, free input); nca (multiline); tan (tangent lines); spl (spline); esp (edit spline); ksb (circle: centre and point); tg3 (circle tangent to 3); 2ek (circle tangent to 2 items); ckr (make full circle from arc); eli (ellipse); k2b (circle: radius and 2 points); k3b (circle: 3 points); 2er (fillet arc tangent to 2 items); osr (arc: centre, radius, angle); osb (arc: centre, point, angle); o2b (arc: radius and 2 points); ckr (make full circle from arc); obt (arc: radius and point to tangent); obd (rectangle); hri (shafts); mno (polygon); bod (point, free input); bup (points on segment, by count); buv (points on segment, by distance); zhr (fillet edges); roh (make a corner); shr (chamfer edges); mpo (erase items); zne (hide items); zvi (unhide items); roz (explode items); rbf (explode font (text to lines)); dpr (dynamic move and rotate); plo (copy into the plane (array)); pos (move); dpo (dynamic (dragged) move); rot (rotate); dro (dynamic rotate); vsg (cut a segment out of an item); ore (trim item by a boundary); dhr (split item by a boundary); dbo (split item at a point); nat (extend item to a boundary); pro (stretch); dpt (dynamic stretch); ekv (offset (equidistants)); zrc (mirror); dzv (dynamic scale); zve (scale); mte (modify solids)
- [ ] panel 24 "3D Translation <sys NT>": ~121 (posun dle y); ~120 (posun dle x); ~122 (posun dle z); ~888 (vlečení dle x); ~889 (vlečení dle y); ~890 (vlečení dle z); ~84 (posun dle předchozí); ~116 (posun obecně); ~852 (vlečení dle předchozí); ~884 (vlečení obecně); ~88 (posun dle jiné x); ~89 (posun dle jiné y); ~90 (posun dle jiné z); ~856 (vlečení dle jiné x); ~857 (vlečení dle jiné y); ~858 (vlečení dle jiné z); ~1110 (d.rot. dle jiné y); ~1109 (d.rot. dle jiné x); ~1111 (d.rot. dle jiné z); ~85 (rotace dle jiné x); ~86 (rotace dle jiné y); ~87 (rotace dle jiné z); ~118 (rotace dle y); ~117 (rotace dle x); ~119 (rotace dle z); ~1141 (d.rot. dle x); ~1142 (d.rot. dle y); ~1143 (d.rot. dle z); ~82 (rotace dle předchozí); ~114 (rotace obecně); ~1106 (d.rot. dle předchozí); ~1138 (d.rot. obecně); ~594 (směr x dle předchozí); ~626 (směr x obecně); ~597 (směr x dle jiné x); ~598 (směr x dle jiné y); ~599 (směr x dle jiné z); ~370 (směr y obecně); ~338 (směr y dle předchozí); ~343 (směr y dle jiné z); ~342 (směr y dle jiné y); ~341 (směr y dle jiné x); ~498 (směr z obecně); ~466 (směr z dle předchozí); ~469 (směr z dle jiné x); ~470 (směr z dle jiné y); ~471 (směr z dle jiné z); ~1637 (všechny osy podle jiného); ~1652 (průsečík úsečky s rov.); ~1638 (průsečík osy s rovinou); ~368 (y podle normály); ~624 (x podle normály); ~496 (z podle normály); ~592 (x proti normále); ~336 (y proti normále); ~464 (z proti normále); ~1616 (rovina proti jiné); ~1648 (rovina souhlasně ); ~1650 (definice osy rotace); ~1651 (vektor posunu); ~1636 (vektor směrování os); ~101 (koncový bod); ~64 (střed oblouku); ~99 (střed křivky); ~109 (střední bod); ~98 (mezi dvěma); ~100 (distance od lokace); ~107 (absolutní); ~103 (mezi dvěma ve vzd.); ~112 (ref. bod tělesa); ~111 (nejbližší); ~97 (zhasne osy); ~65 (zobrazí osy); ~61 (zpět); ~62 (zachytávat i umísťované); ~60 (nezachytávat umísťované); ~110 (nový ref. bod); ~78 (nové ref. těleso); ~43 (kopírovat); ~42 (kopírovat identicky); ~45 (nekopírovat); ~10 (umístit)
- [ ] panel 25 "3D Translation <sys Unix>": ~10 (umístit); ~43 (kopírovat); ~45 (nekopírovat); ~42 (kopírovat identicky); ~114 (rotace obecně); ~82 (rotace dle předchozí); ~117 (rotace dle x); ~119 (rotace dle z); ~118 (rotace dle y); ~85 (rotace dle jiné x); ~86 (rotace dle jiné y); ~87 (rotace dle jiné z); ~116 (posun obecně); ~84 (posun dle předchozí); ~120 (posun dle x); ~122 (posun dle z); ~121 (posun dle y); ~890 (vlečení dle z); ~889 (vlečení dle y); ~888 (vlečení dle x); ~1143 (d.rot. dle z); ~1142 (d.rot. dle y); ~1141 (d.rot. dle x); ~592 (x proti normále); ~464 (z proti normále); ~336 (y proti normále); ~884 (vlečení obecně); ~852 (vlečení dle předchozí); ~1138 (d.rot. obecně); ~1106 (d.rot. dle předchozí); ~101 (koncový bod); ~64 (střed oblouku); ~99 (střed křivky); ~109 (střední bod); ~98 (mezi dvěma); ~100 (distance od lokace); ~107 (absolutní); ~1616 (rovina proti jiné); ~1648 (rovina souhlasně ); ~626 (směr x obecně); ~594 (směr x dle předchozí); ~370 (směr y obecně); ~338 (směr y dle předchozí); ~498 (směr z obecně); ~466 (směr z dle předchozí); ~65 (zobrazí osy); ~97 (zhasne osy); ~61 (zpět); ~62 (zachytávat i umísťované); ~60 (nezachytávat umísťované); ~110 (nový ref. bod); ~78 (nové ref. těleso); ~111 (nejbližší); ~1637 (všechny osy podle jiného); ~1638 (průsečík osy s rovinou); ~1652 (průsečík úsečky s rov.); ~1650 (definice osy rotace); ~1636 (vektor směrování os); ~1651 (vektor posunu); ~103 (mezi dvěma ve vzd.); ~112 (ref. bod tělesa); ~88 (posun dle jiné x); ~89 (posun dle jiné y); ~90 (posun dle jiné z); ~597 (směr x dle jiné x); ~598 (směr x dle jiné y); ~599 (směr x dle jiné z); ~342 (směr y dle jiné y); ~341 (směr y dle jiné x); ~343 (směr y dle jiné z); ~469 (směr z dle jiné x); ~470 (směr z dle jiné y); ~471 (směr z dle jiné z); ~857 (vlečení dle jiné y); ~856 (vlečení dle jiné x); ~858 (vlečení dle jiné z); ~1109 (d.rot. dle jiné x); ~1110 (d.rot. dle jiné y); ~1111 (d.rot. dle jiné z); ~624 (x podle normály); ~496 (z podle normály); ~368 (y podle normály)
- [ ] panel 26 "Not Used (old) <sys NT>": 
- [ ] panel 27 "Not Used (old) <sys Unix>": 

## 5. Typed commands (lib/commands.cz; Czech comment as in the file, without accents)
### 2D commands (commands.cz type 2)

- [x] `car` — line, free input (kresleni cary). TRIED: clicks and typed x,y; prompt "bod lomené čáry (F4 další volba)"; right click stores it (yellow on layer obrys) and asks for the next; Esc discards; shots/line-unconfirmed.png, coordinate-prompt.png
- [x] `sip` — arrows (kresleni sipky)
- [x] `gra` — graph (kresleni grafu)
- [x] `osy` — axes (kresleni os)
- [x] `obd` — rectangle (obdelnik). TRIED: prompt "zadej první roh obdélníku", two clicks draw it, command repeats; shots/rectangle.png
- [x] `mno` — polygon (mnohouhelnik)
- [x] `tan` — tangent lines (tangenty (tecny)) (third pass)
- [x] `bod` — point, free input (bod)
- [ ] `bkr` — points on circle/arc, by count (body na kruznici)
- [x] `bup` — points on segment, by count (body na usecce pocet)
- [x] `buv` — points on segment, by distance (body na usecce vzdalenost)
- [x] `ksr` — circle: centre and radius (kruznice stred radius) (section 0)
- [x] `osr` — arc: centre, radius, angle (oblouk stred radius)
- [x] `ksb` — circle: centre and point (kruznice stred bod na obv.)
- [x] `osb` — arc: centre, point, angle (obl. stred bod na obv.)
- [x] `k2b` — circle: radius and 2 points (kruznice 2 body strana stredu)
- [x] `o2b` — arc: radius and 2 points (oblouk 2 body strana stredu)
- [x] `k3b` — circle: 3 points (kruznice 3 body)
- [x] `o3b` — arc: 3 points (oblouk 3 body)
- [ ] `obt` — arc: radius and point to tangent (oblouk bod tecna) — partly, section 0
- [x] `poz` — note (text) (poznamka)
- [x] `tex` — lines of text (text psany v radku) (section 0)
- [x] `eli` — ellipse (elipsa)
- [x] `sra` — hatching (srafovani) (section 0)
- [x] `kho` — horizontal dimension (kota horizontalni) (section 0)
- [x] `kve` — vertical dimension (kota vertikalni) (third pass)
- [x] `ksi` — oblique (aligned) dimension (kota sikma)
- [x] `kra` — radius dimension (kotovani radiusu)
- [x] `kdi` — diameter dimension (kotovani diam. (prumeru))
- [x] `kuh` — angle dimension (kotovani uhlu)
- [x] `kdr` — surface roughness symbol (kotovani drsnosti)
- [x] `mpo` — erase items (mazani polozek). TRIED: prompt "vyber položku k vymazání (F4 mazaní celého výkresu)"; click marks (magenta), right click erases; line gone, rectangle left; shots/07, 08
- [x] `zne` — hide items (zneviditelneni) (third pass)
- [x] `zvi` — unhide items (zviditelneni) (third pass)
- [x] `etx` — rewrite text (editace textu)
- [ ] `ptx` — move a text line (posun textu) (third pass: move not completed)
- [ ] `stx` — change text width (sirka textu (zmenit)) (third pass: not completed)
- [x] `atx` — change text attributes (atributy textu (zmenit)) (third pass)
- [x] `ekt` — rewrite dimension and tolerance (editace koty) (third pass)
- [x] `pkt` — move dimension text (posun kotovaciho textu) (third pass)
- [x] `roz` — explode items (rozpad plozek) (third pass)
- [ ] `pre` — partial section line (broken line) (prerusovaci cara)
- [x] `mvr` — change layer of items (modifikace vrstvy) (third pass)
- [ ] `mpe` — change pen of items (modifikace pera) (third pass: popup buttons did not react)
- [ ] `mst` — change line style of items (modifikace stylu cary) (third pass: popup buttons did not react)
- [x] `dbo` — split item at a point (deleni polozky bodem)
- [ ] `dhr` — split item by a boundary (deleni polozky hranici) — partly, section 0
- [x] `ore` — trim item by a boundary (orezani polozky)
- [x] `nat` — extend item to a boundary (natazeni polozky k hranici)
- [x] `ckr` — make full circle from arc (cela kruznice z oblouku)
- [x] `roh` — make a corner (vytvoreni rohu)
- [x] `vsg` — cut a segment out of an item (vytrzeni segmentu z polozky)
- [x] `shr` — chamfer edges (srazeni hran)
- [x] `zhr` — fillet edges (zaobleni hran) (section 0)
- [x] `pos` — move (posun polozek)
- [ ] `dpo` — dynamic (dragged) move (dynamicky posun)
- [x] `rot` — rotate (rotace polozek)
- [ ] `dro` — dynamic rotate (dynamicka rotace)
- [x] `zve` — scale (zvetseni polozek)
- [ ] `dzv` — dynamic scale (dynamicke zvetseni)
- [ ] `dpr` — dynamic move and rotate (dynamicky posun a rotace)
- [x] `zrc` — mirror (zrcadleni) (third pass)
- [x] `ekv` — offset (equidistants) (ekvidistanty)
- [ ] `pros` — stretch, old version (protazeni polozky stare)
- [x] `plo` — copy into the plane (array) (kopirovani do plochy)
- [ ] `sit` — grid (sit)
- [x] `ram` — drawing frame (ramecek)
- [x] `vkv` — horizontal construction line, free (vodorovna konstrukcni cara volne) (third pass)
- [ ] `vkp` — horizontal construction line, by increment (" prirustkove)
- [ ] `vka` — horizontal construction line, absolute (" s absolutnim pocatkem)
- [ ] `vkt` — horizontal construction line, as tangent (" jako tecna)
- [x] `skv` — vertical construction line, free (svisla konstrukcni cara volne) (third pass)
- [ ] `skp` — vertical c.l., by increment (" prirustkove)
- [ ] `ska` — vertical c.l., absolute (" s abs. pocatkem)
- [ ] `skt` — vertical c.l., tangent (" jako tecna)
- [ ] `1kv` — angle-1 construction line, free (1 uhlova k.c. volne)
- [ ] `1kp` — angle-1 c.l., increment (" prirustkove)
- [ ] `1ka` — angle-1 c.l., absolute (" s ab. pocatkem)
- [ ] `1kt` — angle-1 c.l., tangent (" jako tecna)
- [ ] `1kn` — set angle 1 (" nastaveni jejiho uhlu)
- [ ] `2kv` — angle-2 c.l., free (2 uhlova k.c. volne)
- [ ] `2kp` — angle-2 c.l., increment (" prirustkove)
- [ ] `2ka` — angle-2 c.l., absolute (" absolne)
- [ ] `2kt` — angle-2 c.l., tangent (" jako tecna)
- [ ] `2kn` — set angle 2 (" nastavit jeji uhel)
- [ ] `m1v` — erase one horizontal c.l. (mazani 1 vodorovne k. cary)
- [ ] `m1s` — erase one vertical c.l. (" 1 svisle konstrukcni cary)
- [ ] `m11` — erase one angle-1 c.l. (" 1 1uhlove k.c.)
- [ ] `m12` — erase one angle-2 c.l. (" 1 2uhlove k.c.)
- [ ] `mvv` — erase all horizontal c.l. (" vsech vodorovnych k.c.)
- [ ] `mvs` — erase all vertical c.l. (" vsech svislych k.c.)
- [ ] `mv1` — erase all angle-1 c.l. (" vsech 1uhlovych k.c.)
- [ ] `mv2` — erase all angle-2 c.l. (" vsech 2uhlovych k.c.)
- [x] `mvk` — erase all construction lines (" vsech konstrukcnich car) (third pass)
- [ ] `sou` — query coordinates (souradnice - zjisteni)
- [x] `vzd` — query distance (vzdalenost - zjisteni). TRIED: two clicks on opposite corners: "vzdálenost = 116.102, úhel = 31.1303 / delta X = 99.3822, delta Y = 60.0229"; shots/04-distance.png
- [ ] `uhe` — query angle (uhel - zjisteni) — partly, section 0
- [x] `pol` — item information (polozka - informace)
- [ ] `vrs` — check layer usage (vrstvy - kontrola obsazeni)
- [ ] `pmn` — add to a selection set (pridani do mnoziny) (third pass: set menu and prompt only)
- [ ] `vmn` — remove from a set (vypusteni z mnoziny)
- [ ] `smn` — empty a whole set (smazani mnoziny)
- [ ] `kmn` — check sets (kontrola mnoziny) (third pass: set menu only)
- [x] `for` — drawing format (sheet size) (format nastavit) (third pass)
- [ ] `plt` — plot (kresleni na plotter)
- [x] `ubl` — save block (ulozeni bloku) (third pass, refused)
- [x] `vbl` — insert block (vyvolani bloku) (third pass)
- [x] `ibl` — integrate (create) block (integrace bloku) (third pass)
- [ ] `ebl` — edit block lines (editace bloku)
- [ ] `erb` — edit block reference point (editace referencniho bodu bloku)
- [ ] `ili` — integrate line into block (integrace linie)
- [ ] `vsy` — create symbol (vytvoreni symbolu) (third pass: saving not observed)
- [x] `vls` — insert symbol (integrace symbolu) (third pass)
- [ ] `isy` — integrate into symbol (integrace do symbolu)
- [x] `eda` — edit attribute (editace atributu) (third pass)
- [x] `eab` — edit block name (editace jmena bloku) (third pass)
- [ ] `pri` — title-block mask (predloha informace) (third pass: file dialog only)
- [x] `zin` — fill in title block (zadat informaci) (third pass)
- [ ] `ztx` — justify text (zarovnani textu) (third pass: not completed)
- [x] `khz` — horizontal dims from a baseline (kotovani horizontalni zakladna)
- [x] `khr` — horizontal chain dims (kotovani horizontalni retez)
- [ ] `hrz` — horizontal chain-baseline dims (kotovani h. retez zakladna)
- [ ] `kvz` — vertical baseline dims (kotovani vertikalni zakladna)
- [ ] `kvr` — vertical chain dims (kotovani vertikalni retez)
- [ ] `vrz` — vertical chain-baseline dims (kotovani v. retez zakladna)
- [ ] `skz` — oblique baseline dims (kotovani sikme zakladna)
- [ ] `skr` — oblique chain dims (kotovani sikme retez)
- [ ] `srz` — oblique chain-baseline dims (kotovani s. retez zakladna)
- [x] `nca` — multiline (nasobne cary) (third pass)
- [x] `asr` — automatic hatching (aut. srafy)
- [x] `hri` — shafts (hridele) (third pass)
- [x] `khd` — horizontal diameter (D) dim (horizont. D)
- [ ] `kvd` — vertical D dim (vert. D)
- [ ] `ksd` — oblique D dim (sikme D)
- [x] `hza` — horizontal thread dim (horizont. zavit)
- [ ] `vza` — vertical thread dim (vert. zavit)
- [ ] `sza` — oblique thread dim (sikme zavit)
- [ ] `dza` — thread diameter dim (D zavitn)
- [ ] `srv` — pattern hatching (srafovani vzorem) — partly, section 0
- [ ] `asv` — automatic pattern hatching (srafovani vzorem autom)
- [ ] `vlt` — insert text file (vlozeni textoveho souboru)
- [ ] `exa` — extract block attributes (parts list) (extrakt atributu bloku)
- [ ] `zas` — remove association (zrusit asociaci)
- [ ] `tas` — create association (tvorba asociace)
- [ ] `gzi` — graphic entry of information (graficke zadani informace)
- [ ] `eas` — edit association (editace asociace)
- [ ] `dpt` — dynamic stretch (dynamicke protazeni)
- [ ] `eko` — edit dimensions (editace kot)
- [x] `spl` — spline (spline)
- [ ] `esp` — edit spline (editace spline)
- [ ] `ucs` — user coordinate system (uzivatelske souradnice)
- [ ] `zpo` — highlight item (zvyrazni polozku)
- [ ] `zul` — save view (zoom ulozit)
- [ ] `zvv` — recall view (zoom vyvolat)
- [ ] `rp3` — solid of revolution (rotacni soucast)
- [ ] `ep3` — extruded profile (vytazeny profil)
- [ ] `pzi` — positioning (pozicovani)
- [ ] `rpr` — revolve less than 360 (rotace < 360)
- [ ] `jeh` — pyramid (jehlan)
- [x] `2er` — fillet arc tangent to 2 items (tecny radius ke 2 elementum)
- [x] `2ek` — circle tangent to 2 items (tecna kruznice ke 2 elementum)
- [ ] `taz` — tension spring calculation (tazna pruzina)
- [ ] `tla` — compression spring calculation (tlacna pruzina)
- [ ] `vps` — feather-key joint calculation (vypocet spojeni perem)
- [ ] `rbf` — explode font (text to lines) (rozbiti fontu)
- [ ] `vds` — spline joint calculation (vypocet drazek)
- [ ] `vkk` — pin calculation (vypocet koliku)
- [ ] `vss` — screw calculation (vypocet sroubu)
- [ ] `vkh` — torsion calculation (vypocet krutu)
- [ ] `mkb` — keyboard mapping (mapovani klavesnice)
- [ ] `vlo` — bearing load calculation (vypocet unosnosti lozisek)
- [ ] `voh` — shaft bending calculation (vypocet ohybu hridelu)
- [x] `tg3` — circle tangent to 3 (tecna ke 3 kruznicim)
- [ ] `vcs` — spur gear calculation (vypocet celniho soukoli)
- [ ] `vks` — bevel gear calculation (vypocet kuzeloveho soukoli)
- [ ] `rep` — repair blocks (reparace bloku)
- [ ] `vrp` — belt drive calculation (vypocet remenovych prevodu)
- [x] `pro` — stretch (protazeni polozky)
- [ ] `chp` — 2D area properties (charakteristika 2d plochy)
- [ ] `prch` — rectangle-to-circle transition (development) (prechodka obdelnik-kruznice)
- [ ] `srb` — screw surface (development) (sroubova plocha)
- [ ] `rop` — rotational transition (development) (rotacni prechod)
- [ ] `avr` — automatic layer switching (automaticke prepinani vrstev)
- [ ] `osyl` — linear axes (kresleni os linearnich)
- [ ] `osyk` — circle axes (kresleni os kruznic)
- [ ] `zsy` — changes in symbol libraries (zmeny v knihovnach symbolu)
- [x] `ksv` — weld symbols (kotovani svaru)
- [x] `ktp` — form and position tolerances (kotovani tvaru a polohy) (third pass)
- [ ] `otv` — group of holes (skupina otvoru) (third pass: fails at the second point)
- [ ] `mp3o` — change pen of 3D axes (modifikace pera os 3d)
- [ ] `zme` — change scale (zmena meritka)
- [ ] `srr` — section hatching (srafovani rezu)
- [ ] `srrv` — section pattern hatching (srafovani rezu vzorem)
- [ ] `zre` — cancel a chosen re-export (zruseni reexportu)
- [ ] `zpe` — cancel previous 3D export (zruseni predchoziho exportu)
- [ ] `zpx` — change export drawing order (znaceni poradi exportu)
- [ ] `pr2` — old/new export from 3D (prepnuti poradi exportu)
- [ ] `icn` — edit icon menu (editace ikonoveho menu)

### General commands (type 1)

- [x] `tpr` — text parameters (textove parametry) (third pass)
- [x] `spr` — arrow parameters (sipky parametry) (third pass)
- [x] `kpr` — dimension parameters (kotovaci parametry) (third pass)
- [ ] `sms` — delete a drawing file (smazat soubor vykresu)
- [ ] `ppr` — plotter parameters (parametry plotteru)
- [ ] `uljs` — save old 2D format (ulozit stary 2d format)
- [x] `ces` — file paths (nastaveni cest (pathnames)) (third pass)
- [x] `zvu` — sound (zvuk) (third pass)
- [ ] `zal` — changes before backup (pocet zmen do zalohy)
- [ ] `scr` — screen buffer, circles (buffer obrazovky, kruznice)
- [x] `ape` — cursor aperture, coordinate read-out (velikost apertury)
- [ ] `nba` — colours (nastavit barvy)
- [ ] `vsv` — define/set hatch pattern (nastav srafovaci vzor)
- [ ] `ulj` — save as (ulozit vykres). PARTLY: refused: "demo nepíše soubory na disk" (try.md)
- [x] `vyv` — open/new (vyvolat vykres). TRIED: opened existing and new drawings; shots/11-open.png. Unknown name: dialog "Definice souboru / Soubor nenalezen, nastav atributy": jednotky milimetry (mm) | palce; formát výkresu A4 220x307, A3 430x307, A2 604x430, A1 851x604, A0 1199x851, formát definovat; měřítko 1:1 1:2 1:5 1:10 2:1 5:1 jiné; síť zapnuta, nastav síť, rozteč 5 5 5 5 50 50; OK/Ven
- [ ] `uca` — save part (ulozit cast)
- [ ] `vca` — attach (merge) a drawing (vyvolat cast (spojeni vykresu))
- [ ] `imp` — save current settings as default (ulozeni implicitnich hodnot vykr)
- [ ] `ptv` — parametric shapes (parametricke tvary)
- [ ] `sys` — operating system (operacni system)
- [ ] `prg` — external program (externi program)
- [ ] `vtx` — view a text file (vypis textoveho souboru)
- [ ] `vkr` — browse drawings (vykres prohlednout)
- [ ] `akn` — activate symbol library (aktivace knihovny symbolu)
- [ ] `ntv` — mouse button mapping (nastaveni tlacitek vstupu)
- [ ] `vin` — list title-block information (vypis informaci)
- [ ] `arc` — archive (archiv vykresu)
- [ ] `kon` — quit (konec programu)
- [ ] `prn` — print output (vystup tisk)
- [ ] `nti` — printer setup (nastaveni tiskarny)
- [ ] `tma` — record a macro (tvorba makra)
- [ ] `tro` — translate output (preklad vystup)
- [ ] `tri` — translate input (preklad vstup)
- [ ] `vom` — switch ortho off (vypinani ortho modu)
- [ ] `zst` — upper/lower case of input string (zmena vstupniho stringu)
- [ ] `sca` — line width (sirka cary)
- [ ] `las` — laser printer (laserova tiskarna)
- [ ] `nlt` — laser printer setup (nastaveni laserove tiskarny)
- [ ] `scl` — line width for laser print (sirka cary laser.tisku)
- [ ] `esc1` — (store whole screen; internal) (###ukladani cele obrazovky)
- [ ] `jed` — format and units (jednotky)
- [ ] `zje` — change units (zmena jednotek)
- [ ] `vsv` — define/set hatch pattern (vytvorit vzor)
- [ ] `ama` — masks for archive and attributes (archivacni maska)
- [ ] `vyi` — erase title-block data (vymaz informace)
- [ ] `tkm` — mask for archive - title block transfer (tvorba krizove masky)
- [ ] `man` — manual (manual)
- [ ] `setdbg` — debug settings (nastaveni odladovani)
- [ ] `dvy` — open another drawing (dalsi vykres)
- [ ] `f3opt` — F3 choice (F3 volba)
- [ ] `f4opt` — F4 choice (F4 volba)
- [ ] `hci` — help on current activity (help cinnost)
- [ ] `hco` — help on communication (help komunikace)
- [ ] `prk` — redraw (prekresleni)
- [x] `nvs` — layer settings (nastaveni vrstvy) (section 0)
- [x] `ste` — step mode (step mod). TRIED: dialog "zadej krokový pohyb 2D kurzoru" (dx kurzoru 1, dy 1; Zrušit krokový pohyb/OK/Zpět/Ven); OK: letter S under x/y, read-out goes to whole mm; shots/step-dialog.png
- [ ] `ort` — ortho mode (ortho mod)
- [ ] `zvy` — switch drawing (zmena vykresu)
- [ ] `info` — status report (vypis stavu)
- [ ] `reg` — regenerate (regenerace)
- [ ] `red` — redo (redo)
- [x] `und` — undo (undo)
- [ ] `cal` — calculator (kalkulacka)
- [ ] `nor` — ortho off (vypne ortho)
- [ ] `zoom` — zoom (zoom)
- [ ] `vyr` — zoom window (zoom vyrez)
- [ ] `stm` — zoom by centre and scale (zoom stred meritko)
- [ ] `pan` — pan (pan)
- [x] `zau` — zoom all (zoom automaticky vse). TRIED: zoom all; content ran off the sides in this window (line and text cut), zfo is safer
- [ ] `poh` — bird's-eye view (zoom pohled)
- [x] `zfo` — zoom to sheet format (zoom format). TRIED: view of the whole sheet; used for testdata pictures
- [ ] `zpr` — previous zoom (zoom predchozi (undo jen 3d))
- [ ] `zdy` — dynamic zoom (zoom dynamicky)
- [ ] `zmm` — zoom min-max (zoom min-max)
- [ ] `kvy` — close drawing (konec vykresu)
- [ ] `nst` — step mode off (vypne step)
- [ ] `nkl` — keyboard mapping (nastavi klavesnici)
- [x] `hks` — batch file conversion (Export/Import) (hromadna konverze souboru). TRIED: tried "z dxf": 18 files converted; picture shots/10-convert.png. "do dxf"/"do igs(2D)" refused (try.md)
- [ ] `pda` — add drawing to archive (pridat vykres do archivu)
- [ ] `nov` — new features (nove funkce)
- [ ] `2d` — switch to drawing (2D) space (prepne do kresliciho prostoru)
- [ ] `3d` — switch to model (3D) space (prepne do modeloveho prostoru)
- [ ] `tst0` — test function (testovani funkce)
- [ ] `n3d` — set 3D solid creation (nastavi tvorbu 3d)
- [ ] `nwi` — window properties (nastaveni windows)
- [ ] `nmy` — mouse movement (nastaveni pohybu mysi)
- [ ] `nar` — archive settings (nastaveni archivu)
- [ ] `n3l` — 3D body placement setting (nastavi 3d vstupy)
- [ ] `infs` — system information (informace o systemu)
- [ ] `n3z` — 3D display settings (nastavi zobrazeni 3d)
- [ ] `ndz` — dynamic redraw setting (nastaveni dynamicke zmeny obrazu)
- [ ] `zrd` — zoom redo (3D) (zoom redo (jen 3d))
- [ ] `ulo` — save (ulozit vykres pod stejnym jmenem). PARTLY: refused: "demo nepíše soubory na disk" (try.md)
- [ ] `uv1` — save view 1 (ulozit vyrez 1)
- [ ] `uv2` — save view 2 (ulozit vyrez 2)
- [ ] `uv3` — save view 3 (ulozit vyrez 3)
- [ ] `uv4` — save view 4 (ulozit vyrez 4)
- [ ] `uv5` — save view 5 (ulozit vyrez 5)
- [ ] `uv6` — save view 6 (ulozit vyrez 6)
- [ ] `uv7` — save view 7 (ulozit vyrez 7)
- [ ] `uv8` — save view 8 (ulozit vyrez 8)
- [ ] `vv1` — recall view 1 (vyvolat vyrez 1)
- [ ] `vv2` — recall view 2 (vyvolat vyrez 2)
- [ ] `vv3` — recall view 3 (vyvolat vyrez 3)
- [ ] `vv4` — recall view 4 (vyvolat vyrez 4)
- [ ] `vv5` — recall view 5 (vyvolat vyrez 5)
- [ ] `vv6` — recall view 6 (vyvolat vyrez 6)
- [ ] `vv7` — recall view 7 (vyvolat vyrez 7)
- [ ] `vv8` — recall view 8 (vyvolat vyrez 8)
- [ ] `nfo` — dialog font size (nastaveni fontu dialogu)
- [ ] `upg` — accept upgrade (new menus) (akceptovani upgrade)
- [ ] `ngl` — OpenGL settings (nastaveni OpenGL)
- [ ] `wpr` — print (Windows printers) (vystup tisk windows)
- [ ] `ntw` — Windows print setup (nastaveni tisku windows)
- [ ] `wps` — print to the default Windows printer (vystup default system tisk windows)
- [ ] `edt` — edit data files (libraries) (editace datovych souboru)
- [ ] `esc` — leave command / Esc (esc)
- [ ] `ema` — ASCII export mask (exportni maska)
- [ ] `n2v` — 2D selection window type (nastavi typ regionu 2d)
- [ ] `p3dz` — toggle 3D display (prepne 3d zobrazeni)
- [ ] `net` — network card number (cislo sitove karty)
- [ ] `niz` — set isometric view (nastavi 3d izo pohled)
- [ ] `n2e` — position of 2D edit panel (nastavi 3d polohu panelu editace 2d)
- [ ] `ask` — assembly communication (komunikace assembly)
- [ ] `man3` — 3D manual (manual 3d)
- [ ] `manb` — manual, go back (manual zpet)
- [ ] `npa` — colour palette (nastavit paletu)
- [ ] `xpr` — print (VariCAD drivers, Unix style) (vystup tisk unix)
- [ ] `nzs` — weld mark settings (nastaveni znacek svaru)
- [ ] `n3r` — keyboard view rotation (nastavi 3d rotaci pohledu klavesami)
- [ ] `dns` — more settings (dalsi nastaveni)
- [ ] `nin` — internet settings (nastaveni internetu)
- [ ] `ind` — internet: home page (internet - domovska stranka)
- [ ] `ino` — internet: orders (internet - objednavky)
- [ ] `inn` — internet: news (internet - popis novinek)
- [ ] `ini` — internet: download new version (internet - download nove instalace)
- [ ] `inz` — internet: comments (internet - pripominky k systemu)
- [ ] `igso` — IGES output settings (nastaveni iges vystup)
- [ ] `faq` — internet: FAQ (internet - faq)
- [ ] `zrv` — cancel all re-exports (zruseni vsech reexportu)
- [ ] `igsi` — IGES input settings (nastaveni iges vstup)

### 3D commands (type 3)

- [ ] `rtp` — rotate view (rotace pohledu)
- [ ] `psp` — pan view (posun pohledu)
- [ ] `pdc` — view to origin (pohled do centra souradnic)
- [ ] `plb` — left side view (pohled levy bokorys)
- [ ] `ppb` — right side view (pohled pravy bokorys)
- [ ] `pna` — front view (pohled narys)
- [ ] `pzp` — back view (pohled zpet)
- [ ] `ppu` — top view (pohled pudorys)
- [ ] `pze` — bottom view (pohled zezpoda)
- [ ] `piz` — isometric view (pohled izo)
- [ ] `z3d` — 3D zoom (zoom 3d)
- [ ] `tte` — transform solids (transformace teles)
- [ ] `mp3` — erase 3D (mazani 3d)
- [ ] `nb3` — 3D colour (nastaveni barvy ve 3d)
- [ ] `zn3` — hide solid (zneviditelneni 3d objemu)
- [ ] `zv3` — unhide solid (zviditelneni 3d objemu)
- [ ] `mte` — modify solids (modifikace teles)
- [ ] `rte` — subtract solids (rozdil teles)
- [ ] `spt` — union solids (spojeni teles)
- [ ] `rtz` — subtract keeping tool (rozdil teles se zachovanim)
- [ ] `rbs` — break Boolean tree (rozbiti booleovskeho stromu)
- [ ] `so3` — 3D coordinates (souradnice ve 3d)
- [ ] `srp` — view rotation centre (stred rotace pohledu)
- [ ] `vz3` — 3D distance (vzdalenost ve 3d)
- [ ] `e32` — export 3D to 2D (export ze 3d do 2d)
- [ ] `r32` — re-export to drawing (reexport)
- [ ] `klz` — solid interference (kolize teles)
- [ ] `klzo` — repeated interference check (kolize teles opakovana)
- [ ] `obj` — solid volume (objem teles)
- [ ] `srpi` — interactive rotation centre (stred rotace pohledu interaktivne)
- [ ] `crp` — partial view rotation (castecna rotace pohledu)
- [ ] `x90` — rotate 90 about X (otoceni okolo x o 90)
- [ ] `x180` — rotate 180 about X (otoceni okolo x o 180)
- [ ] `x270` — rotate 270 about X (otoceni okolo x o 270)
- [ ] `y90` — rotate 90 about Y (otoceni okolo y o 90)
- [ ] `y180` — rotate 180 about Y (otoceni okolo y o 180)
- [ ] `y270` — rotate 270 about Y (otoceni okolo y o 270)
- [ ] `test` — hardware/OS speed test (test systemu na vykonnost hw a os)
- [ ] `3hr` — 3D box (3d hranol)
- [ ] `3va` — 3D cylinder (3d valec). PARTLY: 3D cylinder d40 l60 placed (try.md)
- [ ] `3ko` — 3D pipe elbow (3d koleno trubky)
- [ ] `3kj` — 3D truncated pyramid (3d komoly jehlan)
- [ ] `3di` — 3D flat-bottomed hole (3d dira plochy konec)
- [ ] `3tr` — 3D tube (3d trubka)
- [ ] `3kt` — 3D conical tube (3d kuzel. trubka)
- [ ] `3vs` — 3D chamfered cylinder (3d valec se srazenim)
- [ ] `3vz` — 3D filleted cylinder (3d valec se zaoblenim)
- [ ] `3fr` — 3D milling (3d frezovani)
- [ ] `3ku` — 3D cone (3d kuzel)
- [ ] `3dk` — 3D hole (3d dira)
- [ ] `3ds` — 3D end-mill slot (3d drazka stopkovou frezou)
- [ ] `zh3` — 3D edge fillet (zaobleni hrany ve 3d)
- [ ] `sh3` — 3D edge chamfer (srazeni hrany ve 3d)
- [ ] `pvt` — solid surface area (povrch teles)
- [ ] `mso` — moment of inertia about an axis (moment setrvacnosti k ose telesa)
- [ ] `rep3` — repair 3D (reparace 3d)
- [ ] `rpn` — view along a normal (natoceni pohledu podle normaly)
- [ ] `sro` — subtract solids (rozdil teles)
- [ ] `sso` — union solids (spojeni teles)
- [ ] `sroz` — subtract keeping (rozdil teles se zachovanim)
- [ ] `3sk` — 3D groups (3d skupiny)
- [ ] `alt` — alternative display (alternativni zobrazeni)
- [ ] `ziv` — remove identical constraints (zruseni identickych vazeb)
- [ ] `zvs` — group visibility (zmena viditelnosti skupin)
- [ ] `zss` — group shading (zmena stinovani skupin)
- [ ] `zzs` — group snappability (zmena zachytitelnosti skupin)
- [ ] `zs3` — 3D shading (zmena stinovani 3d)
- [ ] `ase` — assembly import definition (definice assembly import)
- [ ] `asd` — assembly export definition (definice assembly export)
- [ ] `asz` — cancel assembly export (definice assembly export zrusit)
- [ ] `asa` — edit as next assembly part (editovat jako dalsi prvek ass)
- [ ] `asi` — cancel insertion (zrusit vkladani vybraneho prvku)
- [ ] `asp` — redefine export element (predefinovat exportni prvek)
- [ ] `zai` — remove all imports (zrusit komplet importy)
- [ ] `rga` — regenerate all constraints (regenerace vsech vazeb)
- [ ] `rez` — sections (cut views) (obsluha rezu)
- [ ] `pgr` — presentation graphics (prezentacni grafika)
- [ ] `eda3` — edit 3D attributes (editace 3d att)
- [ ] `exa3` — archive from 3D (archiv ze 3d)
- [ ] `hzt` — bulk attribute change (hromadna zmena attributu)
- [ ] `eav` — edit 3D from selection (editace 3d z vyberu)
- [ ] `zav` — assign attributes to all solids (zadani attributu vsech teles)
- [ ] `pol3` — 3D item data (udaje o 3d polozce)
- [ ] `stat` — 3D statistics (statistika 3d)
- [ ] `zrc3` — mirror solids (zrcadleni 3d teles)
- [ ] `klzz` — show interference (kolize teles zobrazit)
- [ ] `kos` — assembly interference (kolize v sestave)
- [ ] `kosn` — interference, pick unchecked (kolize v sestave, vyber nekontrolovan)
- [ ] `kosv` — interference, only picked checked (kolize v sestave, jen vyber kontrolovan)
- [ ] `koss` — interference, only among picked (kolize v sestave, jen vyber mezi sebou)
- [ ] `br3` — 3D distance point-plane (vzdalenost ve 3d bod-rovina)
- [ ] `bv3` — 3D distance point-cylinder (vzdalenost ve 3d bod-valec)
- [ ] `rov` — cylinder dimensions (rozmer valce)
- [ ] `rzv` — surface development (rozvin povrchu)
- [ ] `zve3` — scale solids (zvetseni 3d teles)
- [ ] `vzt` — distance between two solids (vzdalenost dvou teles)
- [ ] `uhr` — angle of flat faces (uhel rovinnych plosek)


## 6. Dialogs
- Start: "Demo verze - nezapisuje editované soubory na disk" (OK / Zpět / Ven).
- Unknown command: "neznámý příkaz" (shots/unknown-command.png).
- Open "vyber výkres k editaci": Definované cesty (lib\\, draw\\, 1. .\\, 2. .\\), Přípony *.dwb *.dxf *.igs, jednotka, Adresář, Soubor, OK/Zpět/Ven.
- Converter "Hromadná konverze souborů": z dxf, do dxf, z igs, do igs(2D), do igs(3D) (greyed); Nastavení, Výstupní adresář, Výst. adr. stejný, Konvertuj, Zpět, Ven.
- Overwrite: "soubor ... existuje": Přepsat, Přepsat vše, Přeskočit, Zrušit konverzi, Ven; progress "1 z 19, ESC stop".
- New drawing "Definice souboru" (see `vyv`), step (see `ste`), layers "Vrstvy" (see `nvs`).
- Menu Snap opened during a command: Trvale, Jednorázově, Úhel are usable; the key items (Souřadnice K ...) are greyed.
