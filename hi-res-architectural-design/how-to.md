# Running it
MAME 0.285 `apple2ee`, DOS 3.3, `-gameio paddles`, inside `tools/box`. Kit in `~/work/hires-arch`
(copies of the scripts are in `notes/scripts/`; roms apple2e, a2diskiing, d2fdc from oc-try-apple2). Display :389.

    tools/box timeout 200 bash -c 'W=$HOME/work/hires-arch; bash $W/scripts/go.sh $W/disks/prog.do'   # boot to the design menu, paused
    tools/box timeout 500 bash -c 'W=$HOME/work/hires-arch; bash $W/scripts/run.sh $W/run/steps.txt'    # unpause, steps, pause
    tools/box bash -c 'bash $HOME/work/hires-arch/scripts/quit.sh'                                      # stop (writes disks back)

- `disks/prog.do` is a copy of the disk from `original/`; `blankdos.py OUT.do` makes a picture disk.
- Steps (`hr.py`): `at PX PY` (screen dot, sets the paddles), `t TEXT`, `k Return|Escape|space|Left`, `w SEC`,
  `fast`/`slow`, `s NAME` (screenshot in shots/), `disk 1 PATH`, `cmd peek 2000 8192` (screen memory to cfg/ack.txt).
- The first key after SIGCONT gets lost: hr.py presses Shift first. Give text screens 2 s before the next key.
- After a label is printed the program waits for one more key; after erase, load and view too.
- `td.py 1|2|3` + `td.sh` draw and save all test drawings on `disks/td.do`.
