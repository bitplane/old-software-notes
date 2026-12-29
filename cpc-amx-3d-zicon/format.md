# AMX 3D Zicon files

Reader: `tools/zicon3d.py` (also renders .zsc). Source: the program's BASIC (ZICON+.RXM, unprotected), lines 760 and 1160-1190.

## .3d
ASCII from `PRINT#9`, CR LF, ends &1A, then junk to the 128-byte record. No AMSDOS header.
`ps` (points-1) / ps+1 lines of `x y z` / `ln` (lines-1) / ln+1 lines of `start end` / `D1 M3 Z5 A3 P2`
(distance, move step, zoom step, rotation step in radians = Rot*pi/360, perspective). y up; screen = coord*P2/(D1-z).
Loaded with `INPUT#9`, so any separators BASIC accepts will do.

## .zsc
`SAVE name,b,&C000,&3FFF`: AMSDOS header + 16K MODE 2 screen.

## .zgr
Meant to be `ox,oy / ln / a,b,c,d ...`; never written (line 1680 does `OPENOUT OU$`, unset). ZDRAW.BAS reads it.
