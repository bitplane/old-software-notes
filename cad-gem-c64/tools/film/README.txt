How the film was made. Nothing is recorded live: gem.py drives VICE x64sc frame by frame over its binary monitor (bm.py, after
the one for programs/cad-m-c64) and keeps the frames at 30 a second of the C64's own time, so a busy computer cannot spoil it.
In a work folder W: these files in em/ (relay.py in scripts/), roms/, vicerc, a copy of the program disk as cadgem.d64.
  em/voice/NN.wav   shared/voice/speak, one for each line of em/script.txt
  W=$PWD SHOP=<workshop> bash em/run.sh boot title create points join edit save view     (in the box)
  W=$PWD SHOP=<workshop> bash em/run.sh spin     the saved figure turned ten degrees at a time by the program, for the opening and end
  python3 -I em/edit.py OUT.mp4                  paces each scene to its line, rings the typed points, slow camera drift, sound
RUN/STOP is sent as character 3, letters as capitals (PETSCII), and the disk is changed through the text monitor (relay.py).
