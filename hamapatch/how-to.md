# Running hamaPatch here

Everything in `tools/box`; put `timeout` inside the box. Scripts in `tools/`
(settings W, N in `env.sh`; they call each other from `$W/scripts`, so copy
them there).

1. Unpack `original/hamapatch.exe` with `7z x` into `$W/unpack`.
2. `bash up.sh init` makes the prefix (UseEGL=N, GrabPointer=N) and copies the
   program to `C:\hama`. Then copy an `mfc42.dll` (6.0, 995383 bytes, found in
   another job's prefix) into `$W/wp/drive_c/hama`.
3. `. lib.sh; start` starts it, picks English, maximises. `quit` stops it.
   Xvfb must run with `-extension MIT-SHM` (up.sh does).
4. `x` pauses the program at the end of each call. `saveas NAME`, `openf NAME`
   use `C:\t\NAME.hmp`. A file step takes 25-40 s with software OpenGL.
