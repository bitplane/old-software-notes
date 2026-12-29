# Drawing files (.mkd), from a look at one shipped sample; we cannot write our own
- Text, CR LF, Windows code page. First line `Malz++Kassner CAD 4.60;` (not "5"). Economy's `.t4g` starts `Malz++Kassner TVG 4.50;` and opens in this program.
- Sections `=NAME=;` ... `=END=;`. Records end in `;`, fields separated by `,`, empty fields = default. Lines beginning `|` open an object or other keyword record (e.g. `|OBJ`). Strings in double quotes.
- `=PAGE=;` holds page number and size in mm (`1,1,,,,210,297;`). `=COLOR=;` is a named colour table.
- Coordinate list exchange file: `Malz++Kassner TXT 5.00;`, lines `,x,y;`, last line `999;` (mm; import is relative to the page centre).
- Reader: `tools/mkd.py FILE` lists sections and `|` records. For `.t4g` geometry use the Economy reader `../../../malz-kassner-cad-45/new/notes/tools/t4g.py` (it refuses the mkd header; adapting it to 4.60 is open).

## Sections and keywords of the shipped sample Bolt.mkd (from mkd.py)
```
Bolt.mkd | Malz++Kassner CAD 4.60;
   DRAWING 
   DEFAULT 
   PAGE 
   COLOR 
   HATCH 
   SYSTEM 
   PEN 
   LINE 
   LAYER 
   OBJECT |OBJ Line|x51 |OBJ StdText|x35 |OBJ DimDist|x11 |OBJ Surface|x10 |OBJ CircArc|x7 |OBJ DimRad|x3 |OBJ DimDia|x1 |END|x1
   EXIT 
```
