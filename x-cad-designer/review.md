# X-CAD Designer 1.0 guide: review

## Followed in the program (1 January 2027)
The worked example, word for word: draw, save by the panel, HPGL plot, close, emulator stopped and started, opened
again. All as written except that the plot needs no Return button after Return (corrected).

## Found in this pass (now in the guide)
- `save drawing name X` / `open drawing name X` work. Without `drawings:` the file goes into the program's drawer.
- `exit xcad`: "The current drawing will not be saved." then "OK to save window the current window configuration?"
  (CANCEL chosen; OK not tried).
- `close menustrip`, `open menustrip name menus:tutorial`; edits to the startup file and the strip take effect.
- `break entity` (pick, "Break point", Return); `trim entity length 20` (line became 20 long, the clicked end moved).
- `change layer`; `define layer name N active` names the active layer; `select layer name N`; `list layer used|colour`;
  `echo layer colour N|none|all`. Colours 0-7 from the `change colours` box and the file's palette.
- `update symbol :` after defining the symbol again (overwrite box). `mirrory` flips left to right.
- `measure area` by points (16000 sq mm for 160 x 100) and `entity` (circle r20: 1256.637).
- `draw line tangential` takes two circles or arcs (a typed point as second pick was refused).
- Draw options: string closed/rectangle, spline closed, ellipse startang/endang/rotate, arc parallel, arrow options,
  fillet notrim, text justify centre/right, text rectangle.
- `define sheet custom`, `select grid size 10 iso xaxis 30`, `select environment undo list` (64K).
- `gridon` with no grid selected did not stop clicks (the earlier "clicks did nothing" was not seen again).

## Seen in the option boxes only, effect not tried
`nographics` (save, close); `select environment autoreturn` (on: draw commands still waited for Return) and
`borders` (off: no visible change), `undo buffersize`; `change colours reset|syscols|last`; `echo layer including|name|layer`;
`define layer echoed`; `draw symbol ... abslayer|explode`; `notextmirror`, `notextrotate`, `notextscale`, `nodimscale`,
`nofontscale`, `activelayer`; HPGL `shadepitch nofill mono`; `plot preferences source screen|drawing`;
`verify entity index|hexdump|count`; `text position manual`; `font spacing`; `text spacing uniform`;
`change symbol angle|mirror*`; `select dimension` run; `change text` other than height.

## Uncertain or open
- `window exclude <type>` asks "Entity" again; how to finish it was not found (left out of the guide).
- Position word `array` answered `\`; `xylock`, and picking by `viewport` / `inside`, not tried (left out).
- The meaning of `xaxis 30` (taken to be the isometric axis angle) was not measured.
- `x <point>` "distance" forms and styles 5, 6 of lines: not tried.
- Starting from Shell and from the HiRes/MedRes icons is read from the disk's scripts; only a Shell start from the
  startup-sequence was run. NTSC cut-off seen once in the first session.
- Epson: "Failed on creating plot file" at larger scales was seen in one session, not retried.
