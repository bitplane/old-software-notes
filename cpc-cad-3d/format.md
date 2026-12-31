# CAD 3D (CPC): saved files

Known from the program's own BASIC (listed from memory with `tools/detok.py`) and checked against files saved by us (`tools/cad3d.py` reads them).

A body is two AMSDOS binary files. Name: up to 7 characters.

## NAME.BIN, the points
Load address &87F0 (34800). Six bytes per point, three little-endian signed words, each ten times the value: **Y, X, Z** (in that order).
Order: object by object, inside an object plane by plane, inside a plane point by point. All planes of one object have the same number of points.
A plane closed with E repeats its first point at the end; if the last point already is the first, E adds nothing, and U with the cross on the last point adds nothing either. An arc is 21 or 22 ordinary points (its start again, the curve, its end; the end is sometimes stored twice: a floating-point loop in the BASIC).

Values are rounded to one decimal, halves away from zero (.25 is stored as 3, -.05 as -1). The range is -3276.8 to 3276.7: an answer past it (INCZ 4000) stops the program from finishing the plane.

### From the typed numbers to the file
For outline point (px, py), answers F, A, B, G, X, Y, Z (angles in degrees): x = px(1+F), y = py(1+F), z = 0; then x,y = x cos A + y sin A, -x sin A + y cos A; then y,z = y cos B + z sin B + Y, -y sin B + z cos B; then x,z = x cos G + z sin G + X, -x sin G + z cos G + Z. Checked on 45 bodies (testdata/fine). Turning in Proyec is not saved, but turning and then saving can leave values 0.1 off.

## NAME1.BIN, the description (697 bytes, load address &8197)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 20 x 32 | one record per object |
| &281 | word | address after the last point (&87F0 + 6 x points) |
| &283 | byte | number of objects |
| &284 | word | points in the objects before the last one |
| &286 | word | 32 x number of the current object (numbered from 0) |
| &288 | 4 x 12 | name, date, time, password, padded with spaces; longer entries are cut at 12; date, time and password may be all spaces. The name field can hold more than the 7 characters of the file name |
| &2B8 | byte | 0 |

Records after the last object are zero in a body made just after starting the program.

Object record (words), n+1 = points per plane, m+1 = planes:
| Offset | Value |
|---|---|
| 0 | (n+1)(m+1)-1 |
| 2 | (n+1)*6 |
| 4 | (n+1)(m+1) |
| 6 | (n+1)(m+1)*3 |
| 8 | address of the object's first point |
| 10 | &DD00 + n-1 |
| 12 | &C500 + m |
| 14..30 | nine words S, S, S+6, S, S, S+2, S, S, S+2, where S is the object's first point again (used by the machine code; the same in every file made) |

The scale settings and the centring of the program (&7BF8 on) are not in the files.
The rest of the last disk record after the data is whatever was in memory: ignore it (the AMSDOS header gives the length).

## Other files the program writes
- Screen (Guarda): NAME.BIN, load &C000, length 16383: a plain CPC screen dump (mode 2 during the projection).
- MPRINT.BIN, load &7BFA, 226 bytes: printer codes and scale, written by option 8 of the printer menu to the program disk.
