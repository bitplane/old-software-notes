# EasyCab Pro 5.0 file formats

The source is `easy3250.zip` from DiscMaster item 10269. Archive SHA-256 `29bfd4d292cfce80eb01940123326a5fb2503f52d495570a56ec0f6ec5233a8c`. Executable SHA-256 `cba19fd0c13c37154e7b3048ce204d99470835daaa9eb17a76585ca6ce21be37`. All original fixtures were saved with the 1999 5.0 Pro release in limited mode. [DiscMaster item 10269](https://discmaster.textfiles.com/browse/10269)

Offsets below start at zero. ECF, ECP and RPL have fixed lengths and no magic bytes, version word or end marker recognized in this set. Identify them by extension, length and field checks together. Strings have a one-byte length followed by that many bytes and enough unused bytes to fill the slot. Treat padding as separate from the value. Some original samples and early test saves retain bytes from a former value after the length shrinks. The tested files use ASCII. Windows-1252 is the reader's assumption for higher bytes.

## ECF cabinet

Each checked file is 3,109 bytes. The designer calculates each board from cabinet dimensions, materials, part counts and construction options. The stored front image is in a separate BMP.

| Start | Structure | Evidence |
| --- | --- | --- |
| 0 | 101 strings of 11 bytes, with decimal parameters | The first five agree with height, width, depth, toe-kick height and toe-kick depth. Shelf/Wide changes only width at 11. Split/MetricDepth changes only depth at 22. |
| 1111 | 51 material-name strings of 15 bytes | Door/Material changes the third name, at 1141, to Baltic birch for the left side. |
| 1876 | 51 thickness strings of 9 bytes | The same pair changes slot 2 at 1894 to `0.375`. |
| 2335 | 51 price strings of 6 bytes | The same pair changes slot 2 at 2347 to `0.60`. The application labels the inch-mode price as cost per square foot. |
| 2641 | 25 inclusion bytes | Top at 2641, back at 2645 and carcass rails at 2660 change between the unmodified New Cabinet working save and Case. The remaining positions follow the order in the shipped inclusion-settings list. |
| 2666 | Section count | Joint/Split changes 1 to 2 when adding one mullion. |
| 2667 | Lower shelf count, first section | Case/Shelf changes 0 to 1. |
| 2668 | Lower drawer count, first section | Wide/Drawer changes 0 to 1. |
| 2669 | Unmapped byte | No controlled change isolated it. |
| 2670 | Lower door count, first section | Drawer/Door changes 0 to 1. |
| 2671 | 161 bytes of section and option data | Unmapped. |
| 2832 | Shelf dado switch | Material/Joint changes 1 to 0 with **Dadoes Shelves** unchecked. |
| 2833 | 276 bytes of further switches and trailer | Unmapped. A mixture of zero and one bytes and short values. Ends at byte 3108. |

The first dimension fields are in the maker's named parameter order, as read from `Dims.dat`. The 93 names there give useful candidates for the first 93 slots. The last eight slots have no names established here. The complete mapping of the 93 named parameters remains unverified. The material groups have room for 51 entries. The program names 41 part categories. Thickness and price entries beyond that can be populated in the packaged samples.

Inch dimensions are confirmed by the cabinet status line, including the exact width change from 31.5 to 37.25. Changing the display to metric and saving Split without editing produced an identical ECF. Entering 943 mm for the depth produced storage text `37.1259100`, and the reopened imperial status showed 37⅛ inches. Keep the decimal text if round-trip fidelity matters. The model has no independently stored vertices or angle records identified here. Changing the left side stock affects the cut report while retaining the same visible cabinet front.

## ECP wall project

Each checked file is 16,668 bytes. Each of four walls has its own elevation dimensions and lists. The fixture pairs identify two orders for linked records. Cabinet and object file names are grouped by wall. Bitmap names and the known placement fields interleave walls. For wall index `w` (0–3) and item index `j`, the corresponding indexes are `18*w+j` and `4*j+w`.

Nonzero numbers in the checked size and position arrays use six-byte Pascal Real48. The first byte is a biased exponent (129 for 1). The next five hold 39 fraction bits, least significant byte first, with the sign at bit 7 of the last byte. A nonzero value is signed `(1 + fraction/2^39) * 2^(exponent-129)`. Exponent zero represents zero. Wall dimensions and the cabinet sizes in the elevation confirm this interpretation. The two count tables decode as 32-bit little-endian unsigned integers.

| Start | Structure | Evidence |
| --- | --- | --- |
| 0 | One 61-byte project description | Empty starts with the 10-byte description written in Project Manager. |
| 61 | Four 101-byte wallpaper names | Seen as relative file names in the packaged projects. Blank in the fixtures. |
| 465 | Four 81-byte wall names | Empty/Wall adds the first name, Upper/Return adds the second. |
| 789 | One unmapped byte | Zero in the fixtures. |
| 790, 814 | Four Real48 wall widths, then four heights | Wall measures 103.5 × 89.25 inches. Return adds 76 × 80 inches on wall 2. |
| 838 | Three more arrays of four Real48-sized slots | Unmapped. |
| 910, 934 | Four lower occupied widths, then four elevated occupied widths | 37.25 and 74.5 for one and two lower units. Upper adds 37.25 to the second array. |
| 958 | 4 × 18 file references, 51 bytes each, grouped by wall | Bases 958, 1876, 2794 and 3712. Wall/One and One/Two add the first two references. Upper/Return adds wall 2's first reference. |
| 4630 | 32 unmapped bytes | Nonzero in packaged projects. |
| 4662, 8946 | Two sets of 84 strings of 51 bytes, interleaved wall-first | In our cabinets both sets store the same relative BMP. In packaged projects the first set can be a short object label, with the second holding a bitmap path. |
| 13230, 13734 | Two arrays of 84 Real48 values, heights then widths | A placed Split reports 35.25 and 37.25 inches. |
| 14238 | 84 Real48 horizontal positions | One/Two places the second at x = 37.25 from the left edge. First units are at x = 0. |
| 14742, 15246 | Two arrays of 84 Real48 vertical values | Lower and elevated cabinets use different arrays. The lower placement's value equals wall height minus cabinet height and is its top coordinate. An elevated one had the same stored value in its own array and was drawn at the top of the wall. The renderer uses wall height minus cabinet height minus this value for the elevated case. Free placement and offsets remain unverified. |
| 15750 | 84 one-byte cabinet flags | Changes to 1 for each placed cabinet. |
| 15834 | 84 one-byte lower-placement flags | Changes to 1 for lower placements. Upper leaves its slot zero. |
| 15918 | 614 bytes of additional flags and values | Unmapped. The packaged examples contain further object data here. |
| 16532, 16548 | Two tables of four little-endian 32-bit counts | Both tables show 3,1,0,0 in Return. Their difference in purpose is unknown. |
| 16564 | One 101-byte background file name | Seen in the packaged files. Blank in the fixtures. |
| 16665 | Last three bytes | Unmapped. Ends at byte 16667. |

A saved blank project can have no wall dimensions. The GUI before saving can offer default values. Reopen the file to tell whether those values were written.

ECP paths are relative to the program's library root in the test setup. A placed cabinet uses its BMP for the elevation and the ECF recipe for editing or calculations. The six fixtures have no program-supplied object pictures or wallpaper. Packaged projects demonstrate external appliance and wallpaper names. Their placements and any room connection data still need investigation. A file with stale names and zero counts was found among the shipped templates, so neither a bare search for printable text nor a count alone is sufficient to recover all file structure.

## RPL raised-panel preset

A file has two 13-byte groups, lower and upper. Within each group, byte 0 switches on the offset for that group. An array of three four-byte records begins at 1. The four bytes are double panel, negative offset, horizontal direction and vertical direction respectively.

PanelH/PanelV switches bytes 3 and 4. PanelV/PanelO switches 0. PanelO/PanelN switches 2. In the fixtures those changes apply to lower section 1. The other lower sections and upper offsets are inferred from the repeated Boolean layout and the corresponding groups on screen. The 26-byte file contains no lengths. The cabinet provides the offset distance and the opening size.

## Cabinet preview BMP and cutting-list TXT

The nine previews use a Windows BMP file header, a 40-byte information header and pixels at byte 54. The pixels are 32-bit BGR with an unused fourth byte of 255, stored bottom row first. Black and white are the only colours in the nine fixture previews. The 31½-inch cabinet is 126 × 141 pixels. The 37¼-inch cabinet is 149 × 141 pixels, giving four pixels per inch in these saves. The screen and its companion BMP show the asymmetric Split design with its drawer and door on the left.

With **All** active, **Save Cutlist Editor To File** creates headerless CSV in a TXT file. The rows end with CRLF. Six fields were read in each fixture row, in this order.

| Column | Meaning |
| --- | --- |
| 1 | Report item number. Can skip a number where lines have been grouped. |
| 2 | Quantity. |
| 3 | Part length. |
| 4 | Part width. |
| 5 | Part name. |
| 6 | Stock name and displayed thickness. |

The unit in the supplied reports is inch. Length and width use decimals. The on-screen editor lists width before length and formats these measures as fractions. The CSV includes neither the on-screen date nor the cabinet filename. Source stock costs are in the ECF rather than these rows. The test has one clean report per cabinet, including the metric-entered cabinet exported in inch mode.

## Added from the fine test set (`testdata/fine`, 1 January 2027)

These replace the "unverified" and "unmapped" remarks above where they overlap.

**ECF text slots.** Slot n (offset 11 × n) holds the parameter on line n of `Dims.dat`, n from 0, for all 93 names (`ParamsAll.ecf` sets every one to a different value). Slots 93–100 stayed "0". A width typed as 900 mm is stored as `35.4330000`.

**Include bytes** 2641–2665 are in the order of `IncParts.dat` (nine switched singly: 2641 Top, 2642 Bottom, 2643 Left Side, 2645 Back, 2646 Front, 2647 Nailers, 2648 Toekick, 2649 Face Frame, 2660 Carcass Rails). Switching Face Frame off also rewrites the text slots: stiles and top and bottom rail 0.75, mid rail, partition rail and both mullion widths 1.125, cabinet offset bottom 0.

**Section records**, 50 bytes each, from 2667, 2717 and 2767:

| +0 | +1 | +3 | +4 | +5 | +6 | +7 | +8 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| lower shelves | lower drawers | lower doors | mullion offset on | partition | partition moved up (33) | moved down (33) | upper shelves |

2666 is the section count. +0 and +1 are checked in all three records, the others in the first only.

**Option bytes** (1 = the box or button is on):

| Byte | Setting | Byte | Setting |
| --- | --- | --- | --- |
| 2823 / 2824 / 2825 | divider 1 centre / flush right / flush left | 2846 | notched dividers |
| 2830 | dadoes for drawer bottoms | 2847 | dado or rabbet bottom |
| 2832 | shelf dado | 2851 / 2852 / 2853 | top rabbet / dado / overlay |
| 2834 | right scribe | 2854 / 2855 / 2857 | carcass rail rabbet / dado / butt |
| 2835 | double partition | 2858 | goes 0 to 1 when Rabbit Back is clicked off |
| 2840 / 2842 | drawer front dovetail / butt | 3096 | length byte (1) of Nailers To Cut |
| 2841 / 2843 | drawer back dovetail / butt | 3097 | Nailers To Cut, a digit |
| 2844 | inset door panels | | |

**Stock.** Thickness and price slot order matches the part list of the Wood Settings grid (0 Top, 4 Cabinet Back checked). The new-wood box kept 13 characters of a longer name and "100." of 100.00. Accents are cp1252 (`ê` = 0xEA), in the ECF, ECP, TXT and `Wood.dat`.

**ECP.**

- The wall counts at 16532 decide what is drawn. A wall holds at most 18 items (the program says so). Records at or beyond the count can be stale: after Undo Last Operation the second cabinet stays in the file and is not shown (`UndoSecond.ecp`). The reader lists these under `stale`.
- The 101-byte name at 16564 is the bitmap chosen with Modes > Background Color (`WallPaper\Wall3.bmp`).
- An object's reference is its caption (`Range`, `Dishwasher` …) and the bitmap name list holds `Graphics\….bmp`.
- x is from the left even when the object was placed "From Right" (dishwasher 24 wide, 10 from the right of 103.5: x = 69.5).
- Wall width typed as 240 was stored as 192. Metric walls are stored as inches (3000 mm = 118.11).
- The description keeps 60 characters. The Label letter of Project Manager is not in the file.

**RPL.** Upper group from byte 13 behaves like the lower one: offset, then double, negative, horizontal, vertical for section 1.

## Reader and comparison

`tools/easycab.py` reads all five kinds in the test set. It reports unmapped binary spans, retains their bytes when nonzero, and warns about nonzero string padding. It rejects wrong fixed lengths and inconsistent BMP or CSV structure. Its SVG option builds one wall from the ECP dimensions, ordering and coordinates, using the original fixture BMPs for the fronts. A missing bitmap is reported and drawn as a box. A full reconstruction of fronts, joinery and millwork from ECF alone is still open.

```sh
python3 -I notes/tools/easycab.py testdata/Base/Split.ecf
python3 -I notes/tools/easycab.py testdata/Projects/Return.ecp --wall 2 --svg return-wall2.svg
```

The images in `testdata/pictures` are from the application after restart. For Return, the reader places two units along the bottom and one at the top of wall 1, and one unit at the bottom of wall 2. The extra wall screenshot shows the same second-wall position. In a 4-pixels-per-inch comparison, every dark pixel in each rendered Return wall was within one pixel of a dark pixel in the corresponding application crop, in both directions. The reader images are in `pictures` beside these notes. Appearance is based on the program-generated front bitmaps. No material colour, project wallpaper, advanced fits or printing behavior was established by this comparison.

The fixtures touch survey point 3 (units), 8 and 15 (external definitions and references), 24 (material attributes), 30 (unknown data to preserve), 45 (materials, with the woodworking meaning of stock and cost), and 77 (placing an item relative to the wall or previous item). A repeated cabinet contributes a generated front and a stock and joinery recipe. That manufacturing recipe and its cut list are the main additions. In the survey, FloorPlan 3D and ArCon model buildings and storeys. EasyCab's observed projects are elevations and cabinet placements. They have useful links to construction recipes for the items fitted to each wall.

The reader gives the named parameters, sections and options; `testdata/fine` (175 files) all parse and 161 typed values agree with it. Before that, it parsed 37 original fixture files and all 28 packaged ECF and ECP files examined. The packaged files stayed in the work area. The upstream oldcad checkout was unavailable, so its suite could not be run on this machine.
