# Standard parts, symbols and plots

Checked in ProCadd version 6.5.0 DOS with original drawings. All integral offsets below are hexadecimal and little-endian.

## Standard part and metric drawing

[BOX.PRT](../testdata/BOX.PRT) is 296 bytes, starts with 02, and has the same identifying fields, entities and four-byte terminator as a drawing. At 0x9e it stores the same 134-byte entity (the four rectangle strokes) as [CSEC0.DWG](../testdata/CSEC0.DWG), byte for byte. Its 0x5d flag byte is 0, compared with 06 in CSEC0. The ID and description fields differ. The suffix was chosen during entry.

[METBOX.DWG](../testdata/METBOX.DWG) and CSEC0 begin with the same header and rectangle written from the same coordinates entered in the running default US units, at 1:1. The only change in the header is byte 0x5d, from 06 to 02, after selecting **METRIC UNITS** in **NEW DRAWING** before writing METBOX. Every nonzero Cartesian float in the rectangle entity was multiplied by approximately 2.54. Its stored box is (−5.08, −2.54, 5.08, 2.54), in centimetres, compared with (−2, −1, 2, 1) inches. Both attribute and length fields agree. This isolates bit 2 of 0x5d for these two complete drawing saves. The standard part uses a different flag combination, so a cleared bit 2 alone does not establish centimetres for every file type.

## Symbol library

[BAR.SYM](../testdata/BAR.SYM), 1724 bytes, opens as a one-definition symbol set. Its early ID (0x01), description (0x10) and revision (0x4c) fields match the DWG field locations. The first slot in a table at 0x70 is u32 0x670; the remaining 383 entries are ffffffff. The first slot of page 1 was the only one filled. Earlier comparisons of the supplied sets showed multiple table entries, one per populated page.

The record at 0x670 is 76 bytes. The fields seen include u16 record length at +0, u16 values 1 at +4 and +6 for its page/slot, ffffffff at +8 (no successor), u16 value 1 at +0c with the picture enabled, and space-padded name BAR at +0e. Four floats at +0x20 give bounds (−2,0,2,0). A standard 28-byte line element starts at +0x30. The same line in [GLINEA.DWG](../testdata/GLINEA.DWG) has identical attributes and coordinates. The single symbol record ends exactly at file end, with no extra drawing terminator. Its preview is generated from the definition geometry in this fixture. The 0x60, 0x62 and 0x64 words are 0x180, 0x612 and 0x180 in this set and both supplied sets. Their functions remain open.

## Plot output and ports

[BOXHP.PLT](../testdata/BOXHP.PLT) and [BOXDM.PLT](../testdata/BOXDM.PLT) describe the same 4×2-inch rectangle at 1:1. The HP-GL stream contains a pen-up start at (−15951,−10668), then four pen-down segments and a final pen 0. The DMPL stream also starts pen-up, moves through (0,0) and (1299,500), draws four segments, returns pen-up to (0,0), and ends with `@`. The rectangle spans 4064×2032 HP-GL units and 4000×2000 DMPL units, matching device settings of 1016 and 1000 units/inch. The linked PNGs in the fixture README are reconstructed from the plot commands.

Opening GLINEA and BPORT separately with the same PR and 1:1 settings produced two byte-for-byte identical 46-byte plots. The editor displayed a diamond on BPORT. The plots contain a single pen-down stroke. The isolated horizontal line was emitted as a very small stroke at the device coordinates in this test, although the rectangle plots had the expected scale. Its scale behavior requires a separate check. The output comparison supports the manual's point that ports are editor marks excluded from the plot.
