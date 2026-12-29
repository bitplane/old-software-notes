# CAD 64 files (worked out from our own saves; reader: tools/read_fig.py)

Both are CBM DOS PRG files. Name: typed name padded with `@` to 8, then `.fig` / `.scr`.

## .fig (7169 bytes, load $0400)
A dump of $0400-$1FFE. Addresses below are C64 addresses (file offset = address - $0400 + 2).

Records from $0400, 10 bytes, five signed 16-bit little-endian words: x, y, z, screen_x, screen_y.
- x, y, z: the corner in model space. x, y are the drawing coordinates the cursor showed; z is the slice depth (0 for slice 1).
- screen_x, screen_y: where the last view put it. Before any view (or any ADD SLICE) only these two hold
  the drawn corner and x,y,z are leftovers (seen in a RAM dump).
- A slice is sides+1 records (first corner repeated at the end); slices follow each other.

Table at $1F00:
| address | meaning |
|---|---|
| $1F01 | number of figures (1 in all files seen) |
| $1F02 | sides per slice of figure 1 |
| $1F03 | number of slices |
| $1F04 | word: start of figure 1's records ($0400) |
| $1F06 | word: end of its records ($0400 + 10 x (sides+1) x slices) |
| $1F08, $1F16, $1F18 | further words ($0476, $0476, $0499 with 2 slices); meaning unknown |

With one slice (ADD SLICE never used) sides = slices = 0 and start = end = $0400: the corners are still
there, but the program's view then draws scattered lines. That was the "broken load" of the first test.
Layout for several figures: not examined. The rest of the dump is unrelated program memory.

## .scr (8193 bytes, load $6000)
A dump of $6000-$7FFE. The first 8000 bytes are a standard C64 hi-res bitmap (320x200, 8x8 cells),
including the menu panel as it stood when saving. The other 191 bytes: unknown.
