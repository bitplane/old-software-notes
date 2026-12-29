# CAD 3D (CPC): saved files

Known from the program's own BASIC (listed from memory with `tools/detok.py`) and checked against files saved by us (`tools/cad3d.py` reads them).

A body is two AMSDOS binary files. Name: up to 7 characters.

## NAME.BIN, the points
Load address &87F0 (34800). Six bytes per point, three little-endian signed words, each ten times the value: **Y, X, Z** (in that order).
Order: object by object, inside an object plane by plane, inside a plane point by point. All planes of one object have the same number of points.
A plane closed with E repeats its first point at the end. An arc is 21 ordinary points.

## NAME1.BIN, the description (697 bytes, load address &8197)
| Offset | Size | Meaning |
|---|---|---|
| 0 | 20 x 32 | one record per object |
| &281 | word | address after the last point (&87F0 + 6 x points) |
| &283 | byte | number of objects |
| &284 | word | points in the earlier objects (not checked) |
| &286 | word | 32 x number of the current object |
| &288 | 4 x 12 | name, date, time, password, padded with spaces |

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
| 14..30 | T, D, D+6, T, T, T+2, T, T, T+2 (T, D = start addresses; used by the machine code) |

The scale settings and the centring of the program (&7BF8 on) are not in the files.
The rest of the last disk record after the data is whatever was in memory: ignore it (the AMSDOS header gives the length).

## Other files the program writes
- Screen (Guarda): NAME.BIN, load &C000, length 16383: a plain CPC screen dump (mode 2 during the projection).
- MPRINT.BIN, load &7BFA, 226 bytes: printer codes and scale, written by option 8 of the printer menu to the program disk.
