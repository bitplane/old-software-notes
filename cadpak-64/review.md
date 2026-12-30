# CADPAK-64 guide: state after the final check (30 December 2026)

VICE 3.9, keyboard version, small paper, NTSC model. Driver: `~/work/cadpak-64/pc/`
(`go.sh LOG script.py`; `lib.py`; snapshot `f1.vsf` = an F drawn and point-extracted).

Confirmed today (shots in that folder's `shots/`):
- Worked example word for word from LOAD: drawn, saved to drive 9, VICE quit, fresh start, loaded, identical on screen.
  `testdata/p.plate` is this file (differs from the earlier one in 3 bytes of working values).
- MEASURE with cursor-set points gives x, y, dx, dy, dist; also in feet at 4 per inch (CLEAR prompts as in the guide).
- Copy in M/T: cursor second point starts at the same size and steps by one original width/height (1,1 press = 2x;
  left = mirrored). Typed points: always original size; T turns 90 and 180; M unmirrored. Another copy needs both points.
  The huge copies and "no second copy" seen before come from this.
- Block extract and copy in: replace, combine, ghost (twice removes), match; color+image / image only; lower right corner.
- Relative coordinates, divide mode (1,3), LINE jointed, horizontal, vertical, parallel; F4; save over a name (error 63);
  ZOOM C= sets a dot.
- No hang in 4 swaps with F7 between, or at the saves made today.

Open:
- LINE right angle: drew only a dot (second point level with the first); guide keeps it as (manual).
- ZOOM: ← did not clear the dot in one try; CTRL not tried; RETURN had not left the view after 2 s.
- F3, C (back to cursor), TOO BIG, space to stop a fill, object and pattern editor CLEAR, ERASE mode drawn with.
- USE OBJECTS with cursor points (enlarge, mirror, second copy): probably the same stepping as copy in; not checked.
- MEASURE with typed points not rechecked. Cursor mirror at exactly the original size not tried.
- No test drawing holds an enlarged, mirrored or turned block copy.
- The two hangs were each seen once, earlier.
- Only from the manual: light pen and mouse versions, SIZEPRG, large size and print, what the print looks like.
