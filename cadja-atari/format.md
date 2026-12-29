# CADja 1.2 file formats

Tried = imported into the demo and seen (pictures in `../testdata/`). Binary = read out of `CADJA_D.PRG`'s strings
(its export is refused in the demo, so no file written by CADja exists here except the shipped `ASC/BEISP_1.ASC`).

## ASCII format (.ASC): `ASCII laden` (151), `ASCII sichern` (152), `ASCII Elementenliste` (153)

Plain text, Atari ST character set, **lines must end CR LF** (LF only: the text record swallows the rest of the file).
No end marker. Numbers use a decimal point. CADja writes up to 11 significant digits.

### Header, three lines (without them: `falsches Format`)
```
M,1,1          Maßstab a,b = scale a:b. M,1,2 gives 1:2: Blatt Info says 1.0 / 2.0 and all is drawn half size
D,4,Q          DIN A format 0-5, then Q (quer, landscape) or H (hoch, portrait). D,3,H gives A3 297 x 420
x0=0,y0=0      the user origin (0-Punkt), in the same coordinates as the elements
```
Coordinates are drawing millimetres from the lower left corner of the sheet, y up, angles in degrees
counter-clockwise from the x axis. x0,y0 moves only the origin that the program shows: with x0=50,y0=50 the
elements stay where they are and `Elementeninfo` reports a point at 20,20 as -30,-30.
(That was the demo's default unit, mm. Other units, command 158, weren't tried.)

### Records
Each starts with `TYPE,layer,pen,linestyle`, followed by its data lines. Unknown lines are skipped silently (tried).

| Type | Meaning | Data lines |
|---|---|---|
| `LI` | Linie | `x=,y=,x1=,y1=` start and end |
| `KR` | Kreis or Kreisbogen (circle, arc) | `xm=,ym=,r=,aw=,ew=` then `x1=,y1=,x2=,y2=,g=` |
| `PU` | Punkt (numbered point) | `x=,y=,nr=` (number 1-2000) |
| `TE` | Text | `x1=,y1=,th=,tw=` then the text on its own line |
| `SC` | Schraffur (one hatching) | any number of `x=,y=,x1=,y1=` lines, then `SCE` |
| `BE` ... `BEE` | a dimension, broken up | binary: the writer puts `BE`, the lines/arcs/text of the dimension, `BEE`, each word on a line of its own. The reader doesn't know `BE`/`BEE` and skips them, so a re-imported dimension is loose lines and text (tried with our `BEM.ASC`) |

- **Layer** 1-40. **41 is the hatch layer** (`Schraffurebene`): tried, `Ebeneninfo` shows it switched on.
- **Pen** (Stift) 1-12: 1=0.25, 2=0.35, 3=0.5, 4=0.7 mm, 5-12 plot at 0.35 (manual). On screen (`Zeige Stifte`)
  1 and 2 differ, 3 and up look alike. 13 is taken without complaint. CADja puts hatching and dimension lines in
  pen 1 and dimension text in pen 2 (manual).
- **Line style** (tried, `LINIEN.ASC`): `Vo` Vollinie (solid), `S-k` Strichlinie kurz (short dashes), `S-l`
  Strichlinie lang (long dashes), `S-p-p` Strich-zwei-Punkt (dash dot dot), `S-p` Strich-Punkt (dash dot),
  `P-p` Punkt-Punkt (dotted). Anything else (`XX`) is drawn solid.

### KR
`aw` = Anfangswinkel, `ew` = Endwinkel: the arc runs **counter-clockwise from aw to ew** (270 to 45 goes through 0).
A full circle is `aw=0,ew=360`. `g` is the flow direction (`Flussrichtung`, command 154): with `g=3` x1,y1 is the
point at aw and x2,y2 the point at ew; with `g=2` they are swapped (109 of the sample's 112 arcs fit this; the other 3
have end points that are off by more than 0.01). The picture is the same (`BOGEN3`, `BOGEN2`). The arc is drawn
from xm,ym,r,aw,ew; x1..y2 are kept as given even if they don't fit (`BOGENW.ASC`, `Elementeninfo`), so write
them correctly or end-point snapping will be wrong (inference).

### PU
Drawn as a star. Layer counts; `Elementeninfo` shows no pen.

### TE
x1,y1 = lower left end of the baseline; `th` = height of the capitals in mm; `tw` = angle in degrees.
Text too small for the screen (2.5 mm at full view) is drawn as a bracket-shaped placeholder. The line may hold
`,` `;` `=`. Umlauts and ß (Atari byte 9E) show. Don't put CP437's ß (E1): it did not show.

### Smallest example
```
M,1,1
D,4,Q
x0=0,y0=0
LI,1,3,Vo
x=20,y=20,x1=100,y1=20
KR,1,3,Vo
xm=100,ym=80,r=20,aw=0,ew=360
x1=120,y1=80,x2=120,y2=80,g=3
TE,1,3,Vo
x1=20,y1=40,th=10,tw=0
Test
```

### Import behaviour (tried)
- The file is **added to the drawing** already loaded; nothing is asked. Clear first with `Zeichn. löschen` (149).
- The screen returns to the menu; `Blatt neu` (80) shows the result.
- The header's scale, sheet and origin replace the current ones (tried on an emptied drawing).
- The active layer may change to that of the file's records (seen once: after `STIFTE.ASC`, whose last record is on layer 5, layer 5 was active).
- A wrong name gives `Datei existiert nicht`.

## Drawing files (.ZEI): `Zeichn. laden` (145), not decoded
Text start, then binary. All six shipped files begin `"CADJA",1,1,<number>,<n>,<n>,<n>,<n>,<n>` CR LF, then a
line of comma-separated 0/1 flags (41 values seen, probably layers 1-40 and the hatch layer), then binary data with
strings (the drawing's texts) at the end. `ZEI/BEISP_1.ZEI` and `ASC/BEISP_1.ASC` may be the same drawing, which
would be the place to start decoding.

## Other files
- `cad_1.par` (13 bytes): `Param sichern`, e.g. `1,1,0,1,0,1`. Also `CAD.PAR`, `CAD.STA` on the disk (start-up settings).
- `.SYM` + `.DAT`: symbol library (`CAD_2000_SYM` / `CAD_2000_DAT` magic).
- `.PLO`: plot file (manual); refused by the demo.
