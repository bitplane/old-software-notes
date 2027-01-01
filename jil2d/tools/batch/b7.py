PRE='.readfiglib MY.LIB;\n'
C=(0,0,4,4)
I='.definst '
H='add (1 1) (3 1) (3 2.5);add-pt 1 2.5;add-pt 1 1;newln;\n'
A='.addfig flag FLAG1.FIG;\n'
D=[
('FIGONE',I+'arrow (2 2) 0 1;',C),
('FIGANG45',I+'arrow (2 2) 45 1;',C),
('FIGSC3',I+'arrow (2 2) 0 3;',C),
('FIGTWO',I+'arrow (1 1) 0 1;'+I+'arrow (3 3) 0 1;',C),
('FIGEXPL',I+'arrow (2 2) 0 3;\n.explode arrow;',C),
('FIGMIRR',I+'finish (1 2) 0 3;\n.select + (all);.mirror selected (2 0) (2 4);unselectall;',C),
('FIGSCALE',I+'arrow (1 1) 0 1;\n.select + (all);.scale selected (0 0) 2;unselectall;',C),
('FIGTITLE',I+'typea (0 0) 0 1;',None),
('MYFIG',A+I+'flag (2 2) 0 1;',C),
('MYFIGTWO',A+I+'flag (1 1) 0 1;'+I+'flag (3 2) 90 2;',C),
('MYNEST',A+'.addfig nest NEST1.FIG;\n'+I+'nest (1 1) 0 2;',C),
('MIXED',H+'.xhatch all 1 0.3 45;newln;\nadd (5 2);circle 0.75;newln;add (4 4) (5 3.5) (6 4);arc3;newln;\nadd (1 3.5);.text 0.25 0 (-1 -1) (Mixed);newln;\nadd (1 -0.5) (3 -0.5) (2 0.25);hdims;newln;\nadd (4 0) (6 0.5);set-layer current 3;set-style current 2;newln;\n'+I+'arrow (4 1) 30 1;',(0,-1,7,4.5)),
]
