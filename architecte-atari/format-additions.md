# ARCOS files (reader: tools/elm.py). Big-endian.

## .elm (elements of a plan or of a library)
Records back to back: u16 n; u8 kind; u8 line type; u16 A; u16 B; f32 bottom; f32 top; n x (f32 x, f32 y), mm, +y up.
| kind | what | A / B | points |
|---|---|---|---|
| 0 | Surf/Vol | A = level byte, 0x20 (?); B = 0 | polygon, first repeated |
| 1 | Ligne/Surf | same | vertices; circle/arc: start, (huge marker, sweep in radians), centre, end |
| 2 | dimension | same | 2 |
| 3 | text | same | 2 (position, direction), then 8-byte pieces: u8 length + 7 characters (cp437) |
| 4 | placed component | A = component number; B = its place (from 1) in the library's .DIR | origin, direction |
| 5 | component header (library; also first in a plan where one was placed, n=0) | A = number, B = 0; "line type" = component type | origin; type 2: + reference point |

After the last record come 8 bytes of leftovers (some samples more: ETAGES 80, PERSP 48).

## .DIR (library index, with NAME.ELM)
Pairs u16 number, u16 start; start counts 8-byte units from 1. The last pair is number 0 with the end.

## .des (480 bytes; one sample 512)
A level table and nothing else: 120 pairs (u16 flag, u16 start), offset 4*(level-1) for level 1..118 and on. flag 1 = shown,
0xFFFF = hidden (Parm > Cacher; level 2 hidden gives FFFF at offset 4). start counts 8-byte units from 1 of that level's first
record in the .elm; the next pair's start is its end. Records are stored grouped by level (an edited element moves). This is
where a placed component's level is. View, scale, zoom, grid, precision, text size, heights, hatching, perspective settings are
NOT in it: plans saved after changing each of them give byte-identical files (1 January 2027).
ETAGES (512 bytes) is off by one level.

## Seen in the test set (testdata/fine, reader compared with the typed numbers)
- Arcs: start, marker (x = huge), sweep, centre, end; the sweep is always negative (clockwise from start to end), -2 pi for a circle.
- Mirrored placed component: line type byte (offset 3) negated (1 -> FF, 2 -> FE); origin and direction point unchanged,
  whatever the mirror axis.
- Text: at most 39 characters; cp437 = Atari codes for the accented letters (82 é, 8A è, 87 ç, 85 à).
- Keyboard moves (Mode > Depl. clav) drop fractions: 1234.5 stored as 1234.0, -0.25 as 0.

## Not known
The 0x20 byte; whether a plan is resolved by component number or by index (B).
