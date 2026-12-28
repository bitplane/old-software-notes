# Controlled drawings

The [fixture index](../testdata/README.md) gives the contents, coordinates and a reopened image for each successful SSD. Every fixture was made from new drawing material. The series covers all drawing tools, both array modes, the other geometry edits, layer flags and drawing setup.

EXACTLB is the first line-and-box preservation specimen. Its SHA-256 is `6c842d8d3008824b775118258e5d50aff4bb7c82ed931d4566bd9e26974e4d14`. Earlier LINE, LONLY and LINEBOX were exploratory saves. The first of those contains a near-zero-length line from a mis-entered dialog, so the early LINEBOX has six records. The exact repeat has five and verifies the intended two shapes.

A failed empty save stopped at byte 2,740 with a write error. The resulting partial file is excluded from the fixtures. The bundled samples used for compatibility checks remain in the original archive.
