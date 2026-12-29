# Landscape drawing, ProDOS $C5 / aux $C006 (little-endian). Reader: tools/land.py
Same layout as Architecture's $C000 (see its notes/format.md): 16-colour palette of $0RGB words at $1E, page height and
width at $4A (378, 320 here), a QuickDraw II picture marked `11 82 01 00 0A 00` at $156 (Architecture: frame at $D2),
then object records.
## Differs from the sister program, or new
- Aux type $C006; finished drawings have the same type as plans.
- The first word is not the fixed 00 00 00 00 of Architecture: A9 E5 03 00 (plans of rectangular houses),
  4E 00 29 00 (CUSTOM1), E6 FE 02 00 (finishing). It looks like a memory pointer.
- **Short lines ($22, $23) store dv before dh** (checked against the polygon points they close); Architecture's note
  says dh,dv, which is worth checking there.
- Plants are a painted and a framed polygon ($71, $70) in an 8x8 4-bit pattern, then short lines; the house is $20/$23/$21.
- **Item fields**: after `80 03 40 xx` and 13 zero bytes: word object number, word 0, word **age**. Number = 2 x the place in LANDSCAPE.OBJS palette order (Window 0, Apple 14, American Holly 30, Pin Oak 38); in FIN1 (a front view) the same plants also appear with number+1 (15, 31, 39): the side-view shape (inferred). Ages match the printed plant list.


- Ageing changes the age words, the bounds and the polygon points; moving changes points and bounds only.
- LANDSCAPE.OBJS ($C5/$C001): before each Pascal name three words: mature height ft, spread ft, years to maturity
  (0,0,0 for house items). Each name is stored several times.
## Object records (partly read)
4-byte next and previous pointers, a word type, data handle(s), bounds v1,h1,v2,h2, 32-byte pattern, 64 bytes FF or
zeros for the house walls. Pointers ($03xxxx, $E0xxxx) differ between sessions.
## Open
The record chain is not walked (land.py stops at the first record after the picture in most files); house size, slope,
scale, custom outline, view identity and where side views are kept are not located. Paint files were never produced.
