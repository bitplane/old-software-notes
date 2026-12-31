# Spectrum C.A.D.: what was explored

## For the writer
The guide is written. Tried: drawing, erasing a line, clear all, the four views, view point moves, b/n/m, w/e/q, k with y and j, h and j moving, l with p, u, i, save and load on tape. From the code or listing only: z's exact target, 9, Shift+9/Shift+t, Microdrive, name defaults. Traps: Space at the save prompt; capital K/M is ignored; Shift+0 clears without asking; erasing needs 0 twice; coordinates wrap.

## Checklist
Evidence: memory dumps and screenshots in the work folder (`shots/`).
- [x] 8/7/6 and shifted: cursor ±5; wraps at 0/255
- [x] u step 5/1; i cursor dot
- [x] p point and line, shared points, p-p dot, o pen up, rubber line
- [x] redraw a line: blink, 0, 0 removes it, points stay
- [x] Shift+0 clears all
- [x] k pick: j marks, other = next; [x] y (cursor jumped, rubber line)
- [x] l crosshair, 7 moves, p jumps to nearest point; [ ] leaving with l
- [x] h move marked points; h then j move all
- [x] w, e, q turns; [x] z moved the model (target from the code)
- [x] 1 2 3 4 views
- [x] x, c move vanishing point; [ ] Shift+x/c (Shift+x changed the value +5), Shift+v redraw
- [x] b, n, m; [x] Shift+n
- [x] Shift+z menu, s, l, c; tape save and load
- [x] Microdrive (Interface 1 ROM in Fuse): FORMAT, save 4 drawings, load them back; ERASE ? answered n; menu stays after a save
- [x] (data job) name cut to 10, empty name CAD-FILE, z centre, view not saved, redraw keeps one line
- [ ] 9 COPY; Shift+9, Shift+t (Shift+t tried once, no note seen)
