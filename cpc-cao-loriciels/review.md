# Review notes (29 Dec 2026, last short round)

Done:
- testdata/CUBE12.BIN: whole cube, 12 edges (V round 8 nodes, then 4 links with P), reopened after a restart. CUBERED.BIN: the same
  after INK1; cell data differs in the pen byte only. Both read with caoread.py. CUBE.BIN (8 edges) kept.
- Seen: P linking; TXT (writing works; DEL did not rub out, tried once); TIO and TLI slide the picture (TLI checked by the picture's
  bounding box, 8 units to the right); ZAV second corner (it zooms the box to the whole window: the guide had this wrong);
  INK2 green, INK3 yellow, INK0 invisible (pen bytes 50, 49, 48); PAN replay in MOD1; COP into a filled cell appends (16 nodes), pen not copied.
- SYS switches ECHELLE and COPIE set to Automatique: flags copie/mode/ech read ('255', '0', '255'); COP with no questions: cell 1 had 24 nodes afterwards
  (24 expected): seen working. Checked in memory, the settings screen itself was not looked at.
- FIN: seen working (screen colour after it: (0, 0, 127)).

Open:
- FLS: ran, but no picture showed a difference; still "from the code". SYS switch MODE and Automatique scale: effect on a view not looked at.
- Three times `EFFSHP` left an empty screen (right after LOD+POV, after INK2, after TXT); the next view command drew normally. Cause unknown.
- IMP printer output never viewed. LOD of a missing name (cells filled with junk) seen once.

Driving it: the slow crosshair is about 17 units/s; its position is the firmware graphics cursor at &B697/&B699 (the cursor words at
&63FF are something else). Cube linking script: work folder cube4.py (run by cube15.sh); features: feat.sh, last.sh, lib r.sh.
