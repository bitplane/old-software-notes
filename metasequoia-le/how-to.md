# Metasequoia LE 2.1a: how to start, drive and stop it (Wine, in tools/box)

Program: `original/mqle21a.zip` (MetasequoiaLE R2.1a, (c)1998-2003 O.Mizno, freeware). No installer: unzip, run `Metaseq.exe`.

Once, in the box (`W` = work folder, `~/work/metasequoia-le`; scripts from `notes/tools/` copied to `$W/tools/`;
export `SHOP` = the workshop folder, `env.sh` takes `tools/sandbox` from there):

    unzip original/mqle21a.zip into $W/app
    tools/sandbox $W -- bash tools/prefix.sh          # prefix $W/wp, UseEGL=N (else OpenGL black), GrabPointer=N
    mkdir -p $W/wp/drive_c/mq $W/wp/drive_c/d; cp -r $W/app/. $W/wp/drive_c/mq/

Then (every call with a timeout inside the box):

    tools/box timeout 90 bash $W/tools/up.sh [file]    # Xvfb :257 (D= to change), program in a 1024x768 Wine desktop; pauses it
    tools/box timeout 90 bash $W/tools/x.sh "c 14 36" "w 1" "s name"   # wake, act, screenshot to $W/shots, pause
    tools/box timeout 60 bash $W/tools/down.sh x       # end program and display, by saved process ids

Files are saved as `C:\d\name.mqo` = `$W/wp/drive_c/d/`, so no home path gets into them.

First run: language dialog: "Other Language" (509,392), OK (506,514). Each run in basic mode: "Now basic mode is set."
(OK at 512,417). Then the window is small: maximise (735,16), and File > Basic mode (47,151) to switch basic mode off
(in our runs the program was ended by killing it, and it came up in basic mode again; a normal File > Exit does keep it off and the window
maximised; whether the renderer is kept was not checked). Then click GL (98,538): the default GDI view is wireframe only.

Driving:
- After Escape on an open menu the menu bar keeps the focus: press `k Escape Escape`, or the next menu click only closes it.
- Menu bar (maximised) y=36: File 14, Edit 46, Attribute 90, Selected 147, Object 201, View 243, Panel 281, Help 321.

More driving:
- `tools/lib.sh` (source it in a step script): `sv NAME` SaveAs .mqo, `op NAME` Open, `pair`, `mpair`, `sel`, `obj`, `ex N NAME` (export).
- The SaveAs dialog remembers the last file type: pick it in the combo (608,412; Home = .mqo) every time.
- The Open dialog keeps the last file name with the cursor inside it (maybe Wine): press End, shift+Home before typing,
  or you get "File does not exist". A dialog left open like that swallows the next steps; end scripts with a screenshot.
- Saving over an existing name asks "replace?" and Return does not replace. Remove the file first.
- "Document has changed. Do you want to save the changes?": Return means Yes and overwrites the open file.
- Keys typed outside a text field are tool shortcuts (q = Scale, ...).
- Panels float. Drag Object Panel to (920,75) and Material Panel (Ctrl+M) to (930,420), as the scripts expect.
- F1 (keycode 67) side view, F2 (keycode 68) top view.
