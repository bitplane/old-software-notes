import sys,os
D=os.path.expanduser(sys.argv[1])
def w(name,lines): open(os.path.join(D,name),'w',newline='\r\n').write('\n'.join(lines)+'\n')
def lst(n): return f'IMPORTEXP "M" "Y" "* *" "C:\\drawings\\x\\{n}.mac"'
L='LINE [0,0] [40,0] [#]'; S='SELECT [20,0] [#]'
X='LINE [0,0] [40,0] [#]'; Y='LINE [30,-10] [30,30] [#]'
C=['LINE [0,0] [40,0] [#]','LINE [0,0] [0,30] [#]']
mods=[('move',[L,S,'MOVE [0,0] [0,10]']),
 ('rotate',[L,S,'ROTATE [0,0] "Y" 90 [#]']),
 ('mirror_h',[L,S,'MIRROR [0,20] "N" "Y"']),
 ('scale',['RECT [10,10] [20,20] [#]','SELECTNAME "* *"','SCALE [0,0] "N" 2 3']),
 ('rep_rect',[L,S,'REPEAT 3 "Y" [0,0] [0,10]']),
 ('rep_polar',[L,S,'REPEAT 3 "N" [0,0] 30']),
 ('drop',[L,S,'DROP [0,0] [0,10] [0,30] [#]']),
 ('trim',[X,Y,'TRIM 2 "Y" [10,0] [30,10] [#]']),
 ('fillet',C+['FILLET 2 "Y" 5 [10,2] [2,10] [#]']),
 ('chamfer_d',C+['CHAMFER "D" [10,0] [0,10] 5 10 [#]']),
 ('chamfer_a',C+['CHAMFER "A" [10,0] [0,10] 5 30 [#]']),
 ('divide',[L,'DIVIDE [20,0] [10,0] [#]']),
 ('join',['LINE [0,0] [10,0] [#]','LINE [20,0] [40,0] [#]','JOINLINE [5,0] [30,0] [#]']),
 ('snip_in',[L,'SNIP "Y" "Y" "Y" [10,-5] [20,5] [#]']),
 ('snip_cir',[L,'SNIP "N" "Y" "Y" [20,0] [25,0] [#]']),
 ('stretch',['RECT [0,0] [40,20] [#]','STRETCH "Y" [30,-5] [#50,25] [40,0] [60,0]']),
 ('el2arc',['ELL [0,0] 40 0.5 0 [#]','EL2ARC [-50,-50] [#50,50] [#]']),
 ('copylayer',[L,S,'COPYTOLAYER "COPY"']),
 ('newlayer',[L,S,'WSNEWLAY "D"']),
 ('parll',[L,'PARLL1 [20,0] [20,5] [#]']),
]
def block(tag,items,store=False):
    out=[]
    for n,(name,cmds) in enumerate(items,1):
        nm=f'{tag}{n:02d}_{name}'
        out+=['DELALL "YES"']+cmds+[lst(nm)]
        if store: out+=[f'STORE "C:\\drawings\\x\\{nm}.drg"']
    return out
w('mod.mac',block('m',mods,True))

H='LINE [0,0] [50,0] [#]'
dims=[('vdim',['LINE [0,0] [0,50] [#]','VDIM "F" [25,25] [0,0] [0,50] ! [#]']),
 ('sdim',['LINE [0,0] [40,30] [#]','SDIM "N" [0,0] [40,30] ! [10,30] [#]']),
 ('adim',['LINE [0,0] [40,0] [#]','LINE [0,0] [0,40] [#]','ADIM "Y" "Y" [20,0] [0,20] [25,0] [0,25] ! ! ! [#]']),
 ('rdim',['CIR [0,0] [20,0] [#]','RDIM [20,0] ! "Y" [#]']),
 ('odim',['ODIM "Y" [0,0] [0,20] [10,0] ! [30,0] ! [#]']),
 ('surveydm',['SURVEYDM [0,0] [40,30] [#]']),
 ('chain',['HDIM "C" [10,20] [0,0] [20,0] ! [50,0] ! [#]']),
 ('arrow',['ARROW [0,0] [30,20] [#30,20] [#]']),
 ('balloon',['BALLOON [20,20] "A1" [#0,0] [#]']),
 ('bubble',['TEXT [0,0] "ABC 123" [#]','ADDRBALN [0,0] [#]']),
]
def stored(n,name,cmds):
    s=f'C:\\drawings\\t{n:02d}_{name}'
    return ['DELALL "YES"']+cmds+[f'STORE "{s}.drg"',f'IMPORTEXP "M" "Y" "* *" "{s}.mac"']
o=[]
for n,(name,c) in enumerate(dims,23): o+=stored(n,name,c)
w('dim.mac',o)
g=[('gcross',['GCROSS [0,0] [20,10] [#]']),('gslope',['GLINESLP [0,0] 30 [#]']),('glinepp',['GLINEPP [0,0] [40,30] [#]']),
 ('gparallel',['GLINEPP [0,0] [40,0] [#]','GLINEPRL "Y" [20,0] 10 [#]']),('gcircle',['GCIR [0,0] [20,0] [#]']),('gcirdia',['GCIRDIA [0,0] "20 40" [#]']),
 ('makegeom',['LINE [0,0] [40,30] [#]','MAKEGEOM [20,15] [#]'])]
o=[]
for n,(name,c) in enumerate(g,33):
    s=f'C:\\drawings\\t{n:02d}_{name}'
    o+=['DELALL "YES"','DELGEOM "YES"']+c+[f'STORE "{s}.drg"']
o+=['DELALL "YES"','DELGEOM "YES"','GCROSS [0,0] [20,10] [#]','GLINEPP [0,0] [40,30] [#]','GCIRDIA [0,0] "20 40" [#]','LINE [-30,-30] [30,-30] [#]','#zoom "A"']
w('geo.mac',o)
