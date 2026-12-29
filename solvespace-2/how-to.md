# Running SolveSpace 2.0 (box, Wine 11)

One file, `original/solvespace.exe` (Win32), no installer, no key. Nothing to set up except a font for TrueType text.

    tools/box bash .../programs/solvespace-2/new/notes/tools/start.sh      # display :114 (DISP=n to change)
    tools/box bash .../new/notes/tools/x.sh "k s" "c 295 325" "m 400 325" "c 495 325" "m 600 500" "k Escape" "k ctrl+z" "s a"
    tools/box bash .../new/notes/tools/stop.sh

start.sh copies the program into its own prefix (`C:\ss\`, where files are saved) and lays the windows out on 1280x800:
drawing at the left, text "Browser" at the right. Origin of the XY plane is at screen (395,375), 5 px = 1 mm (new
drawing, before any zoom). x.sh steps: c, cc, r, m, d (drag, button 1/2/3), wh, k, t, w, s (shot to $W/shots), l,
`sa NAME` (File > Save As, answers Yes to replace), `ex MENU_Y FILE` (File > export; y: image 125, 2d view 142,
section 159, wireframe 176, mesh 193, surfaces 210).

- Font: before starting, copy a TTF (we used LiberationSans-Regular.ttf) to `wineprefix/drive_c/windows/Fonts/arial.ttf`.
- Open: `k ctrl+o`, `t C:\ss\name.slvs`, `k Return`. In a script wait 1.5 s or more; a shot taken too soon can show the
  old picture with a black hole where the dialog was (press f to redraw).
- A dialog left open swallows the next keys: check with `l` (titles "Save As", "Error", "SolveSpace - Message").
  This once saved the wrong drawing over a file.
- Ctrl+N asks "Do you want to save the changes?" when there are unsaved ones (Yes / No / Cancel; No was at 640,436).
