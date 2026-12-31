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
| 5 | component header (library; also first in a plan where one was placed, n=0) | A = number, B = 0; "line type" = component type | origin; types 2 to 5: + reference point |

After the last record come 8 bytes of leftovers (some samples more: ETAGES 80, PERSP 48).

## .DIR (library index, with NAME.ELM)
Pairs u16 number, u16 start; start counts 8-byte units from 1. The last pair is number 0 with the end.

## .des (480 bytes; one sample 512)
Starts with a level table: pairs (u16 1, u16 start), one per level, start in 8-byte units from 1 of that level's first record in
the .elm; the next pair's start is its end. Records are stored grouped by level (an edited element moves). This is where a placed
component's level is. Matches our plans and REZ; ETAGES (512 bytes) is off by one level. The rest (view, settings) is not decoded;
0xFFFF appears in the even words of the samples.

## Not known
The 0x20 byte; the .des view and parameters; whether a plan is resolved by component number or by index (B).
