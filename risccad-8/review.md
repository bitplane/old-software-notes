# Review notes for guide.md (31 December)

Tried in 8.01: the first drawing word for word, F3 save, quit, restart, open; Select > Delete and Move by (X 20, Y -20); group + hatch (Standard > Double rule); making a symbol with a reference point and inserting it; line thickness 2.0 mm; layer colour (Select steps through colours); Display control window; reopening of the test drawings.

Only from the maker's manual (marked "(manual)") or the 8f demo (marked "(8f)"): construction tools (stretch, break, trim, fillet, chamfer, join), Edit, Enquire, most line/circle/arc/point/dimension constructions, snaps other than Grid, Transform boxes other than rectangular array, Printing, plot queues and settings, Preferences beyond the first screen, Keys table. Version differences for 8f come from its guide.

Seen once: Move by; hatch (first attempt drew nothing because nothing was selected); symbol insert with reference point; layer colour; HPGL and Misc plot drivers; RiscDXF both ways; RiscDRAW; Area fill window off screen at 1024x768.

Retry: construction tools; Line > Angle bisect and Arc > Divide (the 8f crashes, never run in 8.01); Adjust on a layer colour field; a fill with an island inside the group; Print with a printer driver; Load template > Load.

Workshop: for Area fill the screen was set to 1280x1024 (Xvfb 1280x1044 on 264, WimpMode in rpc4/hostfs/!Boot,feb, b.py with MODE=1280x1024; tools/p34.sh). The Boot file was restored to 1024x768 afterwards.
