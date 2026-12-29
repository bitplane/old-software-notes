# Review notes (second session, 29 Dec)
Tried: every Edit entry and every Options entry on a two-slice figure, with screenshots (explored.md); AUTO VIEW
rotate; ANIMATE FRAME F, R, clock, G; SAVE/LOAD mode toggling; one-thing test pairs, saved and reloaded.
Found: CIA1 DDRA reads $FB (monitor), so keyboard column PA2 (5 R D 6 C F T X) cannot be typed; c, d, r, t, x were seen
to be lost. The first session's "t and r are often lost" was this.
From the program's code only: what P and Q do (printing). From texts only: publishers (C64-Wiki). No manual found.
Not established: Edit octagon after SLICE is confirmed; Options "box" (nothing visible) and C (ZONE/COLOUR effect);
AUTO VIEW I + -; a finished animation (with FRAMES 0000 it stayed at frame 001); amend 1, 4, 6, 8 and figure 2;
CREATE four arrows; tape; whether P/Q freeze with no printer (the first session saw one freeze).
Seen once, retry: flood fill, brush 3 and 71, freehand, the line tool, H, view four arrows.
No way from CREATE to MAIN MENU without a closed outline was found.

## Checks (third session, 29 Dec)
The second session said here that the guide walkthrough and the pair reload had run; they had not been run to the end or looked at, and its prism.scr picture showed an AUTO VIEW screen, not the loaded file.
Now run and looked at: guide steps 13-16 as written, fresh emulator, bowl comes back; pair-base, -high, -move, -sie4 and prism.scr each loaded after its own restart (pictures in testdata); files read off the images with c1541 are identical to the loose ones and the reader's numbers match the README. bowl.fig reads (142,85) (207,97) (65,97), Z 0 and 35 (only the first corner and depth were seen as read-outs; not in testdata).
P then Q at the main menu with a user-port printer file: no file written, no freeze (one try). work folder print-session2.dump (28672 bytes, Epson ESC K graphics) was written during the second session, so some P or Q press there did print; which screen is not known.
Animation: still not run to its end. A push of 0.2 s took FRAMES 36->35, but 31 more in a row took it to 0000, and it stayed at COMPILE 001. Next try: push one at a time and read the number. No save icon for animations was seen in the SAVE/LOAD screen (.scr and .fig only).
