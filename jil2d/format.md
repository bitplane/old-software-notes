# JIL2D 1b binary drawings

Atari ST, shareware release dated 2 February 1988. The preserved archive is
`Atari Forever 2.iso/serie_v/v_303/v_303.zip`, DiscMaster item 10761.
[DiscMaster item](https://discmaster.textfiles.com/browse/10761)

Archive SHA-256 `dd321b2a75b7432dfebca1da73ebe4cc7942f46b3366642e713615519af33bb5`.
`JIL2D.PRG` SHA-256 `d393ff43a836e317a753200c955b72c17a28e2a0f5f34f199e0dded2dc7da105`.

## File structure

The layout is in `format-additions.md`. What was here came first and put the
flags of each point before its coordinates, when they come after them.

## Reader and shared drawing model

Run the reader with Python 3.10 or newer. It prints the stored values
as JSON or writes a preview with `--svg PREVIEW.svg`. Its supported
subset covers the first series of test drawings and checks for unknown
records, invalid coordinates, truncation and trailing bytes. The additional
fixtures include mixed straight/arc paths, other dimension modes and
external figure instances. Use JIL2D for those previews. The parser can
read the new plain polylines and rotated text in isolation. Styling,
dimension arrowheads and font rendering are outside its exact preview model.

Relevant survey points are **1** (native curves), **3** (units and Y
direction), **4** (drawing scale versus stored geometry), **10** and
**13** (measured points and regenerated dimension graphics), and
**16** (a layer number on each ordinary line). The retained label confirms **7**. The save origin follows the current point in
the tested writer. For exchange, keep the stored origin and avoid
inferring an absolute reference from the path geometry.
