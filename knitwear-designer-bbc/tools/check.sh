. "$HOME/work/bbc/scripts/env.sh"; S=$W/scripts
k(){ bash $S/k.sh "$@"; }
bash $S/stop.sh; bash $S/start.sh nova33k 5 k_chk.ssd >/dev/null 2>&1
brk(){ xdotool keydown Control_L; xdotool keydown 96; sleep 0.3; xdotool keyup 96; xdotool keyup Control_L; sleep 2; }
k t:"*EXEC !BOOT" k:Return s:5 k t:n s:3 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Down s:1 p:c_wrap k:Escape s:1 p:c_esc
brk; k t:"*DIR F" k:Return s:1 t:"*RENAME PATTERN KEEP" k:Return s:2 t:"*CAT" k:Return s:2 p:c_cat t:"*EXEC !BOOT" k:Return s:5
k t:n s:3 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Return s:3 t:"KEEP" k:Return s:6 t:y s:3
xdotool keydown Left; sleep 2; xdotool keyup Left; k k:Return s:3 p:c_edited t:n s:8 p:c_instr
brk; k t:"*EXEC !BOOT" k:Return s:5 k t:n s:3 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Down s:.5 k:Return s:3 t:"NOFILE" k:Return s:5 p:c_nofile
k t:'CHAIN"PATMENU"' k:Return s:5 p:c_back t:n s:3 k:Return s:3 t:c s:1 t:3 k:Return s:1 t:4 k:Return s:1 t:n s:4 t:10 k:Return s:2 p:c_small
python3 -I $S/ssd.py get $W/k_chk.ssd $W/made/chk.files >/dev/null; cmp $W/made/chk.files/F.KEEP $W/made/raglan100.pattern && echo "KEEP unchanged after edit"; ls $W/made/chk.files | tr '\n' ' '
cd $W/shots; python3 -I $S/sheet.py chk.png c_wrap.png c_esc.png c_cat.png c_edited.png c_instr.png c_nofile.png c_back.png c_small.png
