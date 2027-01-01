# ArCon+ 5.04 ACP comparisons

All offsets are zero-based and all numbers are little-endian. Section numbers are the kinds in the main ACP table. Comparisons used the ACPs listed in the [drawing inventory](README.md).

## Asymmetric wall cutouts

Section 23 has a 12-byte header with the number of openings at +8. The examples each have one 127-byte record. Use the start of that record for the offsets below.

| Offset | Type | Value in `cutout-130` | Field |
|---:|---|---:|---|
| 12, 16 | f32 | −2.15, −1.00 | Centre on the wall in project metres |
| 24 | f32 | 0.31 | Left bottom |
| 28 | f32 | 0.95 | Left opening height |
| 36 | f32 | π/2 | Left miter angle in radians |
| 40 | f32 | 0.56 | Right bottom |
| 44 | f32 | 1.15 | Right opening height |
| 52 | f32 | π/2 | Right miter angle in radians |
| 56 | f32 | 1.30 | Width |

The four vertical values are in metres and match the dialog with **Height from ceiling** clear. Raising the right side changes +44 from 1.15 to 1.32. Widening the same free placement changes +56 to 1.74 and moves the centre from −2.15 to −2.37 because the click fixes the +x edge. All other geometric bytes in section 23 agree within each pair. The u32 at +119 equals section 56's payload at +8 in all three files.

## Designed windows

The examples each have a single section 20 entry. Its 12-byte entry header follows the 12-byte section header and has value 3 at +8. In this sample layout, the next part begins with u32 48. Its u32 at +8 varies with the tool. The marker `Fenster-V00.99` starts 92 bytes into each of the six sections.

Offsets in the table below count from the first byte of the marker. Dimension fields are f64 in centimetres.

| Field | Simple | Wide with muntins | With toplight and sill item |
|---|---:|---:|---:|
| Tool code, u32 in the part that begins with 48 | 4 | 3 | 5 |
| Format code, u32 at marker +15 | 3 | 5 | 6 |
| Width | +31 | +39 | +23 |
| Main height | +23 | +23 left, +31 right | +119 |
| Upper arch | +39 | +47 | +55 |
| Lower arch | +47 | | |
| Toplight height | | | +47 |
| Sill item height | | | +151 |
| Height above floor, as typed | +351 | +351 | +351 |
| Frame depth, width | +631, +639 | +631, +639 | +631, +639 |

The simple-window arch pair changes +39 from 0 to 27. The frame pair changes +639 from 7 to 9. Each also changes generated fields later in the section. The wide-window pair changes only the vertical muntin count in the dialog. Marker +55 changes from 0 to −1 with symmetrical division selected. Other changed values include the derived muntin spacing. The negative encoding is verified for one muntin with that division option.

## Solar fittings

The PV and thermal collector both enter **section 25**, alongside the skylight in the earlier `13-parts` drawing. At section +8 the count is one. The record begins at section +12. At record +8 the skylight uses u32 1 and both solar fittings use u32 3. At record +12 the values are 0 for the original skylight, 16 for PV 700 1.05 kWp, and 22 for TK6. The type is repeated at record +136 for these three files.

At record +176 and +180, two f32 values give the size in metres. They are about 3.60 × 3.44 for PV 700 and 3.14 × 2.36 for TK6. At +188 is a u32 string length and at +192 is the catalogue path. The two names are `pv0700_105kwp.aco` and `tk06.aco`. The f32 at record +32 is the clicked x minus half the width, in project metres. The paired roof files keep the same roof outline and profile. Placement also changes derived data in section 17 and adds asset data in section 10.

## Lamp switch

`lamp-on.acp` and `lamp-off.acp` have the same standing-lamp object and identical geometry. Section 3, which holds catalogue objects, differs in exactly one byte at section +145. The `0x1000` lamp record starts at section +90, making this record +55. The byte is `09` with lighting on and `08` with lighting off. The lowest bit is the **With lighting** toggle in this pair. The lamp references `Lamps\Standing\LAMP01.ACO`.

## Save metadata

`wall.acp` and `wall-resave.acp` were saved from the same geometry without an intervening edit. Only section 30 changes among the section payloads. At section +132 there are eight u16 fields in Windows `SYSTEMTIME` order. They give the year, month, weekday, day, hour, minute, second and millisecond. For example, the two wall saves have seconds 47 and 58. This accounts for the save-to-save changes near the end of section 30.

Section 56 is 12 bytes in these samples. Its u32 at +8 stays at 31 in the wall resave and changes after placing openings. The copies we observed in object records suggest tracking a creation or edit revision. The unit and update rule are still open.

## Cross-check against exports

- PCF writes the asymmetric opening as an `Ausp` with duplicate low and high Z values. The lower and upper limits are 31 and 171 cm for `cutout-130`, and 31 and 188 cm for `cutout-right-high`. The two inclined edges are visible in the corresponding VRML vertices. The DXF, HPGL and plan EMF bytes are identical across this height-only pair.
- PCF gives the simple flat window Z limits of 91 and 203 cm. With the 27 cm upper arch it gives 91 and 230 cm. The WRL contains the curved opening and frame. DXF and HPGL are byte-identical across that pair.

## Saved perspective

In `roof-view-before` and `roof-saved-view`, the design camera stays at the same position. The latter adds one named viewpoint. Apart from the save timestamp in section 30, the new 110-byte section 39 is the only change among section payloads. The header u32 at file +24 also rises from 78 to 80.

Section 39 has a 12-byte header with count 1 at +8. Its entry begins at section +12 with u32 values 48 and 62. A block of nine f32 values follows. The u32 at section +56 gives 14 bytes for the name, including its trailing NUL. The bytes from section +60 read `Roof overview`. The entry's 62 bytes cover its 48-byte fixed part and the 14-byte name. A further 36 zero bytes follow in this sample.

The bare roof viewed in Construction mode versus Design mode also changes section 31, including byte +20. Saving an additional named view leaves section 31 byte-identical. The two Design-mode VRML exports are also identical after the WorldInfo title.

## Header count and roof companion records

The u32 at file +24 is 57 in `empty`, 58 in `wall`, and 57 again in `wall-deleted`. It can decrease when geometry is deleted. Its exact accounting is still open.

The single-roof projects have a section 43 of 230 bytes, starting with u32 values 8 and 1. The earlier eight-roof test has values 8 and 8 there. The one-roof section stays at 230 bytes when either solar fitting is placed. The one-roof section has u32 values 24 and 222 at +8 and +12, where 222 is the length remaining after the first eight bytes.

## Opening projects that were put together

Projects made from our own records, with the parts put together by a script, open in ArCon+ 5.04 without a warning if all the sums are right. Things worth knowing when checking them:

- A wrong sum gives "WARNING: The project file is corrupted!". After OK there's no project, and **File > Open** then does nothing for good files either. Close the program and start it again before testing the next one.
- The question about saving the old project comes after the file was chosen, and has the same title, `ArCon+`, as the warning.
- **File > Save As** and a comparison of both files is the quickest check. Walls, openings, blocks, roofs, texts and dimensions come back the same. The program only adds names of rooms.
- **Export 3d information as > VRML** from the 3D view gives the heights to compare. The 3D view also shows colours, which the plan doesn't.
- A file with 5,000 lines, as blocks without any width, opens in a few seconds. 600 virtual walls that cross each other never finished loading.
- Walls have to be looked at on the plan, as those with wrong sides are just missing, without a warning.

The layout is in the formats page for ArCon projects.
