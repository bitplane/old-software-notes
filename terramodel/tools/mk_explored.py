import sys,re
cnt=open(sys.argv[1],encoding='cp1252').read().splitlines()
tried={
 'File Menu/New':'x: "New project name" dialog; asks "Save changes in C:\\d\\test1.pro?" (Yes/No/Cancel) first (a_new.png).',
 'File Menu/Open':'x: "Open file" dialog, type a full path in File name; message pane says "Elapsed time: 0.009 seconds [reading project]" (r_shapes.png).',
 'File Menu/Save project':'x: writes NAME.pro; the version before is kept as NAME.~pr (seen for points).',
 'Draw Menu/Point/Point':'x: command po. Fields Loc, Z, Pn, Name, button Point. Echo "Created Point at 1050.00,1050.00,18.00, Name: TOP   Pn: 5  View: Plan". Name field must be cleared by hand or names pile up (P1, P1P2, ...). Ctrl+A does not select in it; End, Shift+Home, Delete does.',
 'Draw Menu/Polyline/Line':'x: command pl. Fields Loc; buttons Create, Curve, Undo, Close pline, New, ... Echo "Defined first control point in pline." / "Created new pline." / "Added control point 3 to pline." Esc ends (s_pl.png).',
 'Draw Menu/Polyline/Box':'x in the save test (Draw > Pline > Box, two clicks).',
 'Draw Menu/Polyline/Circle':'x: command ci. Fields "Center loc", "Radius"; Tab between, Enter. Echo "New circle - Center: 1060.00,1030.00 with Radius: 20.00". Status: "Creates a pline emulating a circle." (s_ci0.png, s_ci1.png).',
 'Draw Menu/Arc/Curve':'x: command arc. Fields Start, End, Radius, button Type (not tried), OK, Cancel. Start 1010,1060 End 1040,1060 Radius 25 drew an arc (t_arc.png). Which Arc menu entry this is was not checked.',
 'Draw Menu/Text/Single Line Text':'x: command st answers "This command requires another module!" (OK / Products) (s_st0.png).',
 'Draw Menu/Text/Text':'x: command text answers "This command requires another module!" (t_text.png).',
 'DTM menu/Generate Contours':'x: command contour answers "This command requires another module!" (a_con.png). Status: "Creates contour lines from a DTM."',
}
out=[];path=[];on=False
for l in cnt:
    m=re.match(r'(\d)\s+([^=]*)',l)
    if not m: continue
    lv,t=int(m.group(1)),m.group(2).strip()
    if lv==2:
        on = t=='Menu Options'
        continue
    if not on: continue
    path[lv-3:]=[t]
    if '=' not in l:
        out.append(('\n### ' if lv==3 else '\n**')+t+('' if lv==3 else '**'));continue
    key='/'.join(path)
    hit=next((v for k,v in tried.items() if key.startswith(k) and (key==k or key[len(k)]=='/')),None)
    out.append(('- [x] '+' > '.join(path[1:])+' — '+hit[3:] if hit and hit.startswith('x:') else '- [x] '+' > '.join(path[1:])+' — '+hit) if hit else '- [ ] '+' > '.join(path[1:]))
print('\n'.join(out))
