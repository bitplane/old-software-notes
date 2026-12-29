# Perspectives demo: how to run it here

RPCEmu with RISC OS 4.02, in the box, hidden display :189. Work folder `~/tmp/oldcad-box/oc-learn-perspectives-acorn`.
Not tried on RISC OS 5. The program's !RunImage is a tokenised BASIC file: `python3 -I tools/detok.py FILE` lists it
(line numbers quoted in the notes are from that listing).

## Set up
Copy `root/` and `rpc4/` (without `hostfs/Vec`) from `oc-try-procad-plus` (see `programs/vector-riscos/new/notes/how-to.md`).
Unpack `original/perspe.zip` with `roszip.py` (from `oc-learn-risccad-demo/tools`; it writes the `,xxx` type suffixes)
and copy `Perspect/` into `rpc4/hostfs/`. Copy `tools/*` into the work folder's `tools/`.

## Run (scripts have the job name and display in them)
    tools/box timeout 60 bash $W/tools/start.sh       # Xvfb + emulator, no network
    tools/box timeout 90 bash $W/tools/boot.sh        # Cancel the !Boot message, 1024x768, open the Perspect folder
    tools/box timeout 60 bash -c "cd $W; python3 tools/a.py CMD..."      # see a.py's head; adds h: (hold), kd:/ku:
    tools/box timeout 30 bash $W/tools/stop.sh all

Wait some 30 s after start.sh before boot.sh, or the first typed letters are lost. Keys are held 0.12 s for the same reason.
Double-click !Perspect at 55,452 (folder window), Chair at 150,452. The window then opens small: Adjust at 431,346,
drag the Toolbox with g:310,410,895,270. Menu at n:560,330 gives rows Misc 342 ... Coords 540; arrows at x 627.
