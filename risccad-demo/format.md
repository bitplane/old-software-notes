# RiscCAD drawing files (type &020): what is known

Only from the files on the demo disc (the demo cannot write one). Reader: `tools/riscad.py`.

| offset | size | meaning | how sure |
|---|---|---|---|
| 0 | 5 | `RCAD` and CR (0x0D), then zeros | all 16 files looked at |
| 12 | u32 | file version | likely: 150, 154, 155, 156, 500 in examples; 800 in `Trek` and the blank template |
| 16 | 2 x u32 | paper width, height in micrometres | A3 = 420000 x 297000 matches Drawing setup; also 381000 x 254000, 841000 x 594000 |
| 32 | u32 | 1000 in every file | unknown |
| 36 | u32 | 10000, or 1000 (Demo5, SCREW, T9) | unknown |
| 40, 44 | u32 | 1, then 2 or 10 | unknown |

In the blank template `!RiscCAD.Default.BlankA3` (1228 bytes, version 800) layer names start at 0xC8 ("Drawing_border_light"), CR-terminated,
32 bytes apart, with leftover bytes after the CR. The example drawings did not contain the string "Light_outlines"; object records are not decoded.

Opening: the demo (8f) opened `COLUMBIA` (155) and `Trek` (800) with no message. Other versions were not opened. The Messages file has
"This file was created on a previous version of RiscCAD and will now be converted...", "Incompatible file version number. Version %0 required.",
"This is not a recognised RiscCAD drawing."
