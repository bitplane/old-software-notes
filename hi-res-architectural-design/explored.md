# Checklist (from the ARCH.DESIGN listing). T = tried in the program, L = from the listing only.
Start: HELLO title, any key (T); MENU `1`/`2` (T); QUIT -> "GOOD NIGHT!", BASIC prompt (T); NEW, INIT HELLO there (T).

## Design menu `(0-B)`
- [T] 0 main menu; with a picture disk or drive 2 current: FILE NOT FOUND, then DELETEs F$ (lost file seen twice)
- [T] 1 draw  [T] 2 delete (no confirm; RETURN abort L)  [T] 3 print (prompt; RETURN with no card in slot 1 = hang; real printing L)
- [T] 4 catalog  [T] 5 labels  [T] 6 save (current name NONE; "NAME,D2" in quotes)  [T] 7 load (wrong name -> menu)
- [T] 8 erase (Y)  [T] 9 view  [T] A screen scale 50; RETURN re-asks  [T] B shape scale 2, 3; labels overlap

## Drawing keys
- [T] `.` `-` `,` `<` `;`  [T] `/` digit; RETURN = black  [L] colours 2, 4-7  [T] `*`  [T] `+`  [T] `=` (metres until a key)
- [T] `:` XDRAW: same shape twice removes it  [T] ESC -> shape number; 99 re-asks; RETURN = 5 help pages
- [T] RETURN to menu  [T] space, button 0 stamp  [T] ESC drops a blinking shape  [T] other key turns 90 deg, kept for next shape
- [T] letters B D E O Q R T W J Z (others: table from the listing, lines 42-67)  [T] small letter -> last shape, white
- [T] all shapes 1-76 stamped by number (testdata SHAPES-A, -B)  [L] 77 = cursor
- [T] ANGLE stale when exactly vertical  [L] `<` within 2 dots of an edge draws nothing

## Labels
- [T] H, V, any key prints, left arrow, one char + arrow -> menu, leading space erases, same label twice removes,
  signs ' " @ ], unsupported characters leave a gap  [L] beep list, clamp at x 273 / y 184, ESC not special

## Errors (ONERR 63990) [L]
Code 5/6 -> message + DELETE F$ (up to 2 times); any other code -> silently back to the menu, C=3, ROT=64.
