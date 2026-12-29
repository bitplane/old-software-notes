# Checklist (MAME 0.285 unless said; "listing" = read from the BASIC, not tried)
## Start
- [x] RUN" from tape, 5 blocks, VOLUMES.BAS 9088 bytes, unprotected. Caprice32 and MAME. F4 in Caprice32 quit the emulator; `-a 'run"' -a CAP32_TAPEPLAY` worked.
- [ ] with AMSDOS / on 6128: not tried (listing; CPCWiki says 464 without AMSDOS only)
## Outline screen
- [x] arrows, SHIFT+arrows, SPACE, RETURN; readout X=, Y=, np=
- [x] Left press limit: fine at 80, "Memory full in 540" by 90
- [ ] limits 0..299, -178..178; ignored moves; 99-point limit: listing
- [ ] ESC ESC to stop: standard BASIC, not tried
- [ ] fix for line 350: not tried
## Questions
- [x] angles n (default), O with 0,0,0 (black holes) and 0,-30,0
- [x] sweep 360, 270; meridians 13, 9, 5; 500 -> "Subscript out of range in 770"; 1 -> "Division by zero" + "Improper argument in 770"
- [x] scale 1, 0.5; ambient 4, 16 (all white); lamp 12
- [ ] lamp position effects, ranges, brightness formula: listing
## After the picture
- [x] n / o to save; "un autre trace?" o and n (END, Ready)
- [x] redraw after a save is empty
- [x] save to tape recorded in MAME (~190 s of tape); reloaded after restart (cylinder, prism)
- [x] Caprice32 cannot record tape ("Saving tape not yet implemented" in its binary)
## Pictures
