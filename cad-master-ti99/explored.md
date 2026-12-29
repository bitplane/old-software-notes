# Cad Master 1.9: what was explored

## For the writer
Tried: start via E/A option 5; menu; save, restart, load; screens 1-3; overlay; never-saved screen; drawing keys.
From CAD/INS only: TI-Writer and Funnelweb start, FCTN F/S, keys 3 and 4, box key 2, erasing a line with CTRL D.
Open: Exit answered Y; CTRL O (failed 3 times); LOAD under Extended BASIC; screens 8-9 disk full; DEVICE ERROR.
Traps: no confirmation after load/save; screen number does not switch picture; never-saved screen = stripes.

## Main menu
- [x] Draw: opens drawing screen (s1a.png)
- [x] Exit: `EXIT Y/N?` in status line; N goes back (s3f, s3g). [ ] Y
- [x] Load Drawing: silent, menu stays; picture shown after Draw
- [x] Overlay Load: ORs saved screen onto picture (r4: never-saved screen 2 gave stripes)
- [x] Save Drawing: silent; writes SCREENS on DSK1

## Drawing keys
- [x] E S D X C W Z move and draw. [ ] FCTN F/S effect (help)
- [x] 0 eraser symbol (h6); [x] 1, 2 (pen up, rectangle example); [ ] 3, 4 (help); [x] 5 shows arrow pointer (h9)
- [x] 6 / 7 measure off/on: 71 dots = 1.18 at 1"=1'; 47 = .78; 64 = 4.27 at .25"=1' -> dots/60 = paper inches
- [x] CTRL P, CTRL K (w1), CTRL C (w2, slow, dotted sides, clipped at edge); [x] CTRL D (a6/a7 runs)
- [x] CTRL T: box `Enter text`, ENTER places at pencil (s3a). CTRL T did not close it
- [x] CTRL W: `Width N`, E/X, CTRL W leaves; other keys ignored meanwhile
- [x] CTRL S 4 -> .25", CTRL F 8 / 2 -> =8' / =2' (g3, s3b)
- [x] FCTN 4 clears, no question. CTRL O: did not restore (g5, s3d, r2)
- [x] FCTN 8 then 1-9: `Screen` highlighted; number only
- [x] FCTN 9 menu
- [x] CTRL B box: four marks; D X enlarge; F fill; I invert (bottom row stayed, h3); 3 move (h4); [ ] 2 shrink (help)
