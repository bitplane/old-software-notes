# Drawings from MINOS 2.2

The main set, with a list and pictures, is oldcad's test data: `tests/data/minos`. Here is the rest. They were made to compare two files, or came out differently than meant.

| File | What is in it | Compare with |
|---|---|---|
| `destroyed` | the second box of `assembly`; the first was deleted. Nothing of it is left | `hidden` |
| `cut-only-steps` | `solid-box-minus-box`, after an attempt with DBRP to delete what went into it. Nothing changed | `solid-box-minus-box` |
| `cut-tool-replaced` | a round bar was meant to take the place of the second box. **It didn't**: "Branch not found" | `solid-box-minus-box` |
| `cut-tree` | saved after the tree of steps was shown. The tree isn't in the file | `solid-box-minus-box` |
| `corner-between-lines` | two lines that meet at 20,-30. **A rounding was meant** | |
| `faces-to-solid` | four triangles that close a pyramid. **A solid was meant** | |
| `unit-cm-saved-in-mm` | `unit-cm`, opened and saved with the setting at millimetres | `unit-cm` |
| `relink` | `link-named`, opened and saved again. The views are in it twice | `link-named` |

## Reader and screen compared

All 73 drawings of the main set were opened after a restart, and the reader's pictures laid over the screens with `tools/match.py`. For 69 of them, 97 to 100% of the lines of each picture lie within 2 pixels of the other's. The small rest are gaps in dashed lines. Three others have texts: the letters aren't in the file, so the reader draws boxes. The last is `link-named`: the reader finds the part in the library and draws it, and the program shows nothing.

The IGES and VRML files, 13 in all, have the same corners as the reader finds in the drawings.
