#!/usr/bin/env python3
"""helpsweep.py - presses HELP on the icons of the edges given (T L R B; restart between edges, the program can only show about 29 help windows) and keeps each help window's picture
(run/shots/help-<edge><nn>.png). Needs the drawing screen with no dialog open. tools/box python3 -I helpsweep.py"""
import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import drive
TOP=[8,31,57,78,100,123,145,167,189,211,233,255,277,299,321,342,364,386,408,430,452,474,496,518,540,562,584,606,628]
BOT=[11,33,55,77,98,120,143,166,188,210,232,254,276,298,321,342,364,386,408,431,453,475,497,519,541,563,585,607,629]
COL=[27,45,63,81,99,118,136,154,172,190,208,226,244,263,281,299,317,335,353,371]
icons=[('T',i,x,9) for i,x in enumerate(TOP)]+[('L',i,11,y) for i,y in enumerate(COL)]+[('R',i,629,y) for i,y in enumerate(COL)]+[('B',i,x,391) for i,x in enumerate(BOT)]
want=sys.argv[1:] or ["T","L","R","B"]
for e,i,x,y in icons:
    if e not in want: continue
    for c in (f'm:{x},{y}','w:0.3','k:Help','w:1.3',f's:help-{e}{i:02d},130,60,390,110','k:Return','w:1.0'): drive.do(c)
