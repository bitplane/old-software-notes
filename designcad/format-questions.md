# DesignCAD 12: what is still open in the format

The drawings are in `tests/data/designcad/fine` of oldcad.

- In the native drawing headers examined, `4067` stayed zero across the object, layer, lighting, workplane and paper-space changes. It is also zero in the examined 3000 and 2000 headers. The 97 headers omit it. `4066` did not appear in the inspected object records. The meanings of both tags remain open.
- The version examined still generated kind 7 for elliptical arcs in the prior corpus. The older kind 5, corner-based `.dc2` records, and `.dw2` and `.dw3` writes remain open.
- Hatch Fill reported “Command failed!” on a boundary made from four individual lines. The saved hatch pair uses Hatch Line, which accepts either a closed or open single polyline. Raster insertion, texture mapping and animation remain gaps in the fixture set.
