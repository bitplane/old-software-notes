f_LINE0010() { line 10,0; d shot:g_LINE0010; save LINE0010; }
f_LINE0020() { line 20,0; save LINE0020; }
f_LINE10UP() { line 0,10; save LINE10UP; }
f_LINE10RD() { d M:254,12 e; line 10,0; save LINE10RD; }
f_LINES002() { line 10,0; d k:Home k:'Down Down Down Down Down Down Down Down' e f:10,0 e k:period; save LINES002; }
f_BOX10X05() { poly 10,0 0,5 -10,0 0,-5; save BOX10X05; }
f_CIRCLE05() { d k:1 M:160,192 e s:1 k:Home e f:5,0 shot:g_CIRCLE05 e s:1; save CIRCLE05; }
f_DXFL0010() { line 10,0; group; d k:5 k:1 M:160,256 e M:172,348 e y:DXFL0010 k:Return s:2 shot:o_DXFL0010; }
f_TEXTABC1() { d k:5 k:1 M:55,192 e s:1 shot:t1 k:Home e s:1 shot:t2 y:ABC123 k:Return s:2 shot:t3 k:period s:1; d k:period k:1 M:160,256 e M:52,348 e y:TEXTABC1 k:Return s:1 k:Return s:2 k:67 s:3 shot:o_TEXTABC1; }
f_ARC00005() { d k:1 M:266,192 e s:1 shot:t4 k:Home e f:5,0 e f:-5,5 e s:1 shot:g_ARC00005 k:period; save ARC00005; }
