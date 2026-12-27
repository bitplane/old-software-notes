# GFX-CAD 3.2 converter fixtures

The two fixtures are original geometry sent through the standalone Amiga converters supplied on GFX-CAD’s X-FILES disk. The source files are small hand-entered HPGL jobs following the syntax the bundled converters accept. The `.pp` and `.scp` outputs are the exact bytes written by `XPP` and `XSCRIPT` in FS-UAE. These are companion converter fixtures. A working GFX-CAD editor installation is still needed to generate native XDR/SYM, DXF, IFF and plot fixtures.

| Source | Geometry | Professional Page structured drawing | Sculpt 3D/4D script |
| --- | --- | --- | --- |
| [line.hpg](input/line.hpg) | One pen-1 horizontal segment from (400, 400) to (1200, 400). | [line.pp](line.pp) · [read-back picture](pictures/line.pp.png) | [line.scp](line.scp) · [read-back picture](pictures/line.scp.png) |
| [triangle.hpg](input/triangle.hpg) | The same segment, then (1200, 400) to (800, 1000) to (400, 400), continuing the same pen-1 path. | [triangle.pp](triangle.pp) · [read-back picture](pictures/triangle.pp.png) | [triangle.scp](triangle.scp) · [read-back picture](pictures/triangle.scp.png) |

Reproduce these outputs at an AmigaDOS prompt from the directory holding the X-FILES tools, with `test:` assigned to a drawer containing copies of both HPGL inputs.

```text
Stack 40000
XPP test:line.hpg test:line.pp
XPP test:triangle.hpg test:triangle.pp
XSCRIPT test:line.hpg test:line.scp
XSCRIPT test:triangle.hpg test:triangle.scp
```

Keep the HPGL spacing and command boundaries as shown. `XPP` misinterpreted comma-separated coordinates in a second probe. The wrapper’s `.adg` extension is a naming convention. The utility calls its output Professional Page structured drawing.

The pictures were rendered after reading each emitted file from disk. The read-back checked the complete ordered vertex lists, the XPP bounds and the Sculpt script’s zero Z values. The final Sculpt `(0,0,0)` is on its own line after the drawn path and is not connected to the path in the pictures. The intended destination applications were not verified.
