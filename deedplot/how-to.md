# Running DeedPlot 0.53 in the box

Unpack `original/ddplt053.zip` into `$HOME/tmp/<work>/dos/`. DOSBox-X config: `machine=svga_s3`, `output=surface`, `scaler=none`, `aspect=false`, `cycles=fixed 20000`,
`parallel1=file file:deed.prn timeout:1000`, autoexec `mount c dos` and `c:`. Start `Xvfb :N -screen 0 800x600x24`, then
`tools/sandbox --display N $HOME/tmp/<work> -- env SDL_AUDIODRIVER=dummy dosbox-x -conf ... -noprompt -noconsole`.
The 640x480 window sits at +80+100 on the screen (crop `640x480+80+100`; any other offset cuts off the map).

Drive it with `xdotool type` and `xdotool key Return`, 0.3 s between keys. `\n` inside `xdotool type` does not arrive as Enter: send `key Return`.

| Step | Keys |
| --- | --- |
| Start | `deedplt0`, Enter, wait 2.5 s, then Enter 7 times to reach the menu |
| New traverse | `s`, Enter (prefix), Enter (auto number), Enter (start number), title, start remark, `n` (no instant map) |
| One call | Enter (TO), Enter (FROM), direction, distance, remark (each followed by Enter) |
| Switch unit | at the distance prompt type the unit letter and Enter (`m`, `f`, ...), then the distance |
| Save | `q` Enter at TO, then `w`, name, Enter |
| Open | `r`, name, Enter |
| Display | `d`, `y` (original data), Enter, `y` (remarks), Enter (screen) or `y` (printer). On screen: one Enter per row, then Enter, Enter back to the menu |
| Coordinate list | `l`, `n` (keep remarks), `y` (printer), then Enter at `All done` |
| Map | `m`, Enter. The registration notice and the worm are drawn over it: take the picture about 2 s after |

Read appends to what is in memory, and the map cannot be left reliably: restart for every file. Automatic numbering goes past 99 as `:0` ... `;6` (the help gives 99 as the maximum); in one test input stopped being accepted after station 116.
Entry of accented letters: hold Alt and type the CP437 number on the keypad.
