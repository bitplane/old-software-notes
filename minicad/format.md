# MiniCAD files: what little is known

The demo writes nothing, so there are no files of ours to compare. Only the disc's own samples were looked at.

- Drawings `.mcd`, stationery `.sta`; the Open box also lists `.bpt`.
- 157 of 158 `.MCD` files under `ToolKit` and all 9 `.STA` start `00 00 08 22 00 00 00 00`, then e.g.
  `01 ea 5b 24 00 20 00 00 00 41` (bytes 8-11 differ between files). Big-endian, as from the Macintosh.
  The odd one, `SYMBOLS.MCD`, is a text file starting `{Record Format Entries}`.
- The program's own `.OVL` (workspaces) and `MINICAD.RSR` are Macintosh resource forks stored as plain files:
  `tools/rsrc.py` reads them, `tools/menus.py` lists menus and tools.
- No reader for drawings has been written.

## What the demo imports (tried 29 December 2026)
- DXF R12 ASCII and DWG AC1009: yes. DWG AC1015: no ("AD:8, Unsupported AutoCAD version"). Help: R13 or lower.
- Import Text Format is MiniPascal source (CR line ends), the same language as MiniCAD's own "Export Text
  Format" (help topic 500): a way into the program for test content, though nothing can be saved.
