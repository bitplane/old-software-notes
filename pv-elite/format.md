# PV Elite vessel file (.PVI), demo 1.0 of 1995

Read by `pvread.py` in this folder. `check.py ../testdata/fine` compares what it reads with the values that were typed, which are listed in `table.py` (67 files, 870 values, all equal).
The longer notes from the first set of vessels, with what each detail's values mean, are in `../../format.md`; what is here was checked on one-change pairs.

## Layout

A file is a row of records of 384 bytes (24 texts of 16 bytes). Numbers of the vessel are **texts**, padded with spaces: `36`, `0.5`, `5.12346`, `16299.999`. Units are always feet, inches, psi, pounds and F.

Record 0, binary:

| Offset | Type | Meaning |
|---|---|---|
| 0 | 4 bytes | `B1 04 00 00` |
| 4 | 6 characters | `vesbld` |
| 10 | float32 | 0.02 in every file |
| 14 | uint32 | number of parts |
| 18 | uint32 | number of details |
| 22 | uint32 | 3 in every file, also with no heading line or three: not a count of the lines typed |
| 30 | uint32 | number of 64-byte blocks of heading text: 3 heading lines + the title page |

Records 2 and 3 (offset 768): 22 float32 unit factors, the unit system's name at offset 856 (`ENGLISH`), the labels. Records 1, 3 and 5 are zero in a file with no long title.

    pairs = ceil(blocks / 5)          heading: records 4 + 2*i, five blocks of 64 bytes in the first 320 bytes of each pair
    S = 4 + 2*pairs                   settings
    P = 10 + 2*pairs                  parts: two records each, all of them first, from the bottom or left
    P + 2*parts                       details: one record each, after all the parts, in the order of their parts
    one record of spaces              ends the file

So a file is `(P + 2*parts + details + 1) * 384` bytes. One shell: 14 records, 5376 bytes. With one nozzle 16 records, 6144 (record 15 is the spaces).

A deleted part or detail leaves nothing behind (`DELPART`, `NOZDEL`). An inserted part stands at its place in the row (`INSPART`), with whatever joint numbers were typed.

## Offsets in SH1.PVI (one shell)

Part record 1 is at 4608 (record 12), text n (from 1) at 4608 + 16*(n-1).

| Offset | Text | Value | File that changes it |
|---|---|---|---|
| 4608, 4624 | 1, 2 | joints from, to | SHNODE |
| 4640 | 3 | kind: 1 shell, 2 elliptical, 3 torispherical, 4 half sphere, 5 cone, 6 flat, 7 flange, 8 skirt | |
| 4656 | 4 | direction: 1 up, 2 down, 3 left, 4 right | SHH (2 to 3) |
| 4672 | 5 | length, ft | SHLEN |
| 4688 | 6 | inside diameter, in | SHDIA |
| 4704 | 7 | wall | SHTHK |
| 4720 | 8 | corrosion allowance | SHCORR |
| 4736 to 4784 | 9 to 12 | internal pressure, its temperature, external pressure, its temperature | SHPI, SHTI, SHPE, SHTE |
| 4800 | 13 | wind load multiplier | SHWIND |
| 4816 | 14 | material name | SHMAT |
| 4832, 4848 | 15, 16 | long and round efficiency | SHEFF |
| 4864 to 4976 | 17 to 24 | from the material list: three stresses, density, a thickness, two numbers, chart | SHMAT |

The second record of a part (4992) holds what only its kind has (see `PART2` in `pvread.py`). It is blank for a shell and a half sphere.

Details: text 1 joint of the part, 2 kind (1 saddle, 2 platform, 3 packing, 4 liquid, 5 insulation, 6 lining, 7 ring, 8 nozzle, 9 trays, 10 legs, 11 lugs, 12 weight, 13 force), 3 name (16 characters at most, `NOZNAMEL`), 4 distance from the lower joint, then per kind (`DETAIL` in `pvread.py`). The nozzle's class is text 7 (`NOZCLS`), its flange grade text 11 (`NOZGRD`).

## Settings, from record S (6 in most files, offset 2304)

| Where | Meaning | File |
|---|---|---|
| S.1, S.2 | design internal pressure and temperature | SDPRES, SDTEMP |
| S.11 | miscellaneous weight, % | SMISC |
| S.13 to S.16 | the four design boxes, Y or N | SBOX |
| S.21 to S.24, S+1.1 to S+1.8 | load cases 1 to 12 | |
| S+2.1 | wind code: 1 ASCE, 2 UBC, 4 USER DEFINE (3 is presumably NBC, by its place in the list) | SWCODE, SWUSER |
| S+2.2 | wind speed | SWIND |
| S+2.5 | roughness; blank with UBC | SWCODE |
| S+2.4 | blank with USER DEFINE, and S+2.10 is then `0` | SWUSER |
| S+2.21 to .24, S+3.1 to .14 | the typed wind profile: nine pairs of height (ft) and pressure (psf). Only two pairs were typed, which filled S+2.21 to .24; the places of the other seven are inferred | SWUSER |
| S+4.1 | seismic code: 2 UBC, 4 ASCE-93 (1 ASCE-88 and 3 NBC by their place in the list) | SSCODE |
| S+4.2 onwards | the code's values. UBC: zone (2), importance (4), soil (5), force factor (6), hydrotest % (7). ASCE-93: 2 = `1`, 4 = Av 0.05, 5 = Cc 2, 6 = performance factor 1.5 | SSCODE |

## Text

Heading lines are 64 characters at most (a longer one is cut as it is typed). The title page's lines are joined with CR LF and cut into blocks of 64 bytes. Bytes above 127 are stored as the keyboard gave them: with a German layout in DOSBox-X, o-umlaut arrived as `F6` (Latin-1), and the program drew it with code page 437 (`HIGHCHR`).

## Open

Text 7 of S+2, texts 22 and 23 of a part (2 and 0), and whether the full version writes the same.
