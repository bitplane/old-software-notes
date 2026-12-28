#!/usr/bin/env python3
"""Write the current drawing to an Amiga PostScript file through Print Setup."""
import drive as cad

cad.menu(93, 151, 118)
cad.wait(1.0)
cad.click(339, 359)  # PostScript method.
cad.click(541, 431)  # Clear Print Border (on by default).
cad.click(601, 467)
cad.wait(0.9)
cad.click(247, 352)  # Output to a file.
cad.field(561, 347, "dial-board-plot.ps")
cad.field(452, 392, "-1490")
cad.field(453, 413, "-1907")
cad.field(720, 393, "50")
cad.field(720, 413, "50")
cad.wait(0.65)
cad.shot("print-transform")
cad.click(264, 462)
cad.wait(0.65)
cad.shot("print-settings")
cad.click(500, 500)
cad.wait(2)
cad.shot("after-print")
