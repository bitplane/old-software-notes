# Formats

The demo writes no drawing, export or print file, so there is no drawing format to describe and no reader. It does write volume results as plain text
(testdata/volumen.txt: CRLF; header `  Nr  \t       +       \t       -       \t`, an empty line, rows `number right-aligned in 6 \t cut \t fill`, three empty lines, a totals row).
Own format (not seen): `.PYT` documents, `.PPD` prototypes; the exe names PYT versions 7, 8, 9.5 and current. The demo's Open dialog would take them.
Reads (tried): coordinate list (text, `Nr,N,E,Z`, comma, CRLF), DXF (minimal, ENTITIES only), DWG AC1009 and AC1015. See explored.md, "Importing".
On quit it writes its settings to PYTHAGOR.DEF beside the program (from the try run).
