# Sétra Piste 5 files (demo 5.05), what is known

Reader: `tools/piste_read.py`. All binary numbers little-endian; reals in .APL/.PEL are IEEE doubles.
The manual says files of the limited (demo) and full versions are not compatible.

| File | Module | Kind |
|---|---|---|
| .dap / .dpl | plan / long profile data | binary (65024 / 37376 bytes for our small ones), not decoded |
| .Hap / .Hpl | dated history | cp1252 text, CR LF: `REM` header with date, the commands as typed (values included), ends `FIN` date time |
| .Eap / .Epl | command chain for auto recalculation | 60-byte records, words of 6 chars padded with spaces; values appear as `ABS`; ZON is not in it |
| .PIS | cross-section project | binary 49152 bytes. u16 @2 = plan axis elements (5), u16 @4 = first profile no., u16 @6 = last, title at 0x32 (80 chars). Rest not decoded |
| .APL | plan axis, written by TAB into .PIS | 108-byte records: u16 type (1 line, 2 circle, 3 clothoid), name 6 chars @2, doubles from @16: line = x0 y0 s_end x1 y1; clothoid/circle not worked out field by field |
| .PEL | long-profile axis, same idea | 130-byte records: u16 type (1 line, 2 parabola), name, doubles from @16: line = z0 s_end z_end slope% ...; parabola = z0 s_end z_end radius s_apex z_apex |
| .SEM | terrain points | u32 @0 = point count (546), 13200 bytes = 96 header + 546 x 24 (inferred from the size only) |
| .typ | typical cross-sections | binary 2304 bytes for one profile, not decoded |
| terrain.xyz | our import file | text `number x. y. z.`; reals need a decimal point |

In .APL the third element's last value prints as a huge number: probably not a double there.

## Second pass: more files
- Companions: a .PIS is read with .APL (and .PEL) of the same base name. A .PIS copied alone gives
  "forrtl: severe (36): attempt to access non-existent record, unit 2, file ...APL" and an empty .APL is created.
- route1.APL grew from 540 to 756 bytes (5 to 7 records of 108) during the cross-section work; extra records not decoded.
- .DVT: text, CR LF, one change point per line: abscissa (4 dec.), left %, right %.
- .PRO: text, the computation zone lines as typed.  .DES: long-profile drawing settings (not looked at).
- .TRF: fixed-column text blocks. Block header line, then records; layouts per TYPE (1 tabulation, 2 terrain,
  5 project, 6-8 subbase/formation/base, 10 superelevation points) are in the help, Fortran formats 320 (version 3)
  and 400 (version 4). Terrain/project offsets and levels in mm.
- Terrain profiles export: "n X Y ZP" header line, then offset level pairs (m), 3 pairs per line, offsets negative left.
- Terrain points export: "id X Y Z [A]", id = profile*100 + rank, A marks the axis point.
- DXF: ASCII R12-style, POLYLINE/VERTEX/SEQEND and TEXT only.
Reader for TRF/DVT/DXF summaries: tools/piste_text.py.
