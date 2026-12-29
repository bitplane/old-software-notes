# myHouse .myh files (from the supplied samples only; the demo cannot write any)

A `.myh` file is a **Microsoft OLE2 compound document** (magic `D0 CF 11 E0 A1 B1 1A E1`, 512-byte sectors), seen in all 12 supplied samples (`project\*.MYH`, 9216 to 855552 bytes). The contents of the streams have not been decoded. Strings seen raw in HOUSE1.MYH include `Text18`, `standrd`, `photos`, `sablon`. Older `.prj` (myHouse 2.0 or earlier) and DOS `.g2d` files are also read, says the program; none available, not looked at.

`tools/myh.py FILE.myh` lists the streams. Its output for two samples:

## LAMP.MYH

```
LEVEL-0/
LEVEL-0/myHouse native	2264
LEVEL-0/Level description	272
Level names	13
Project Settings	3752
```

## HOUSE1.MYH

```
Flats	43
FLOOR-0/
FLOOR-0/myHouse native	257811
FLOOR-0/Level description	276
FLOOR-1/
FLOOR-1/myHouse native	91305
FLOOR-1/Level description	276
Level names	22
StorageLogs	0
Project Settings	20546
```

## The bill of materials (.xls)

Fichier > Nomenclature... writes an ordinary OLE2 Excel workbook (stream `Workbook`, BIFF8 strings) even in the demo; samples in ../testdata/bill-*.xls.
