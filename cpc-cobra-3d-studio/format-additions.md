# Files
Disk: AMSDOS data format. .OBJ (and .BAK) in user area 1, .ANI in user area 2, program in user area 0.
Checked 31 Dec against the set in testdata/fine (typed numbers = numbers read back). Readers: tools/obj3d.py, tools/ani3d.py.

## .OBJ (and .BAK)
No AMSDOS header. ASCII as BASIC PRINT# writes it, lines end CR LF; the file fills whole 128-byte records and what follows the last value is left-over buffer: ignore it (cut at a &1A if there is one).

| Line(s) | Content |
|---|---|
| 1 | eight integers: max points, max edges, max faces, max points per face, points, edges, faces, K = entries stored for each face (size of the largest face; 0 with no faces) |
| 2 per point | name (one character, case matters: a and A are two points), then "x y z" |
| 1 per edge | two point numbers, counting from 1, in the order typed |
| then | faces x K point numbers, one per line, in face order; a shorter face is filled up with 0 |

- Several values on a line are in BASIC print zones: padded with spaces to columns of 13 characters (a value of 13 or more takes two). Split on white space.
- Numbers: BASIC style, a space where the sign would be for positive values, up to 9 significant digits, exponent form as E+nn / E-nn for very large and small values.
- The maxima are the ones chosen in "Nombre maximum de" (defaults 30, 40, 20, 8).
- The number of decimals shown (Déc) changes the screen only, not the file: compare numbers-fraction.OBJ and numbers-fraction-dec9.OBJ.
- An object with no points cannot be saved.
- Deleted points, edges and faces are not marked: the lists are rewritten without them and numbered again.

## .ANI
128-byte AMSDOS header (type 2 = binary, load &8000, length L at offset 24, little endian), then:

| Offset (after header) | Content |
|---|---|
| 0 | word N = L - 3 |
| 2 | byte FE |
| 3... | one block per picture, each ended by FE (the last FE is the last byte) |

A block is a list of polylines separated by FF; a polyline is a list of (x, y) byte pairs, x to the right, y up, in a square of about 0..200 with (100,100) the middle. So it holds finished 2D drawings (hidden edges already left out), not the object. All 11 supplied animations and ours parse this way.

## Printer output
- "Impression des données": plain text, ESC @, ESC 3 40, object name, then counts and lists ("3 face", "ab", "a( 0 , 0 , 0 )").
- COPY of a drawing: ESC @, ESC 3 21, then per strip CR LF ESC K and 320 columns of 7 dots.

## Other
tools/cpcbas.py lists the BASIC parts; tools/cpcdsk.py lists/extracts the disk. P1-P7 are machine code; P6.$$$ is a working copy of the object.
