# Running LayOut 4.0 and 3.0

DOSBox-X in the box; display 262 was used. Work folder `W` = `$HOME/work/layout-dos` inside the box.

1. Unzip `original/layout40.zip` into `W/un`, `original/layout.zip` into `W/un/v30`.
2. One folder per set of plans: `W/hd/NAME`, with `LAYOUT.COM` and any plans. Used here: `layout40` (4.0 and samples), `layout30` (3.0 and samples), `walk` (4.0 alone), `conv` (4.0 with 3.0 samples), `v3new` (3.0 alone).
3. `tools/box timeout 90 bash .../notes/tools/drive.sh start:NAME:layout s:5 shot:x`
   `start:NAME` alone leaves you at the DOS prompt. C: is `W/hd/NAME`, D: is `W/un`. LPT1 goes to `W/prn/NAME.prn`, overwritten by each job: copy it straight away.
4. Actions: `t:TEXT` (type, Return), `e:TEXT` (the same, slower, for edit fields), `y:TEXT`, `k:"KEYS"`, `n:COUNT,KEY`, `m:X,Y`, `c:` `r:` `mc:` (left, right, middle click), `s:SECONDS`, `shot:NAME`, `sheet:OUT:a,b,c`, `stop` (emulator), `quit` (Xvfb).
   Every run ends by pausing DOSBox-X and the next one continues it.

Traps when scripting:
- Keys sent just after an error message, or into the wrong screen, are lost or shift every later step. Screenshot often.
- Edit fields overwrite: pad text with spaces to the field's width.
- Return at the Function Menu opens the Exit question; a script that sends one Return too many is then answering it.
- A plan folder with no plans skips the file list.

Printer files to pictures: `python3 -I notes/tools/prn2png.py IN.prn OUT.png` (needs PIL). Files to text: `python3 -I notes/tools/ly4.py FILE...`.
