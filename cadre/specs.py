#!/usr/bin/python3 -I
# writes m/NAME.json for every drawing that is typed into the forms
import json,copy,os
os.chdir(os.path.expanduser(os.path.dirname(os.path.abspath(__file__))+"/.."))
F=["fix"]*6
V=["1e8","2e10","3e10","4e10"]
def straight(v=V): return ["straight"]+list(v)
TAP=["tapered"]+V+["5e7","1e10","1.5e10","2e10"]
PIN=["pinned"]+V+["0.1","0.2","0.3","0.4"]
B={"title":"Base: one beam and one load","nodes":[[1,0,0,0],[2,1000,0,0],[99,0,1000,0]],"sections":{"Bar A":straight()},
   "elements":[[1,2,99,"Bar A"]],"bounds":[[1,F]],"loads":[[2,0,-100,0,0,0,0]]}
S={}
def add(name,title,**kw):
    m=copy.deepcopy(kw.pop("base",B)); m.update(copy.deepcopy(kw)); m["name"]=name; m["title"]=title; S[name]=m; return m
def nodes(**kw):
    n=copy.deepcopy(B["nodes"])
    for k,v in kw.items():
        for r in n:
            if r[0]==int(k[1:]): r[1:]=v
    return n
add("BASE",B["title"])
add("NODEY","Base with node 2 raised by 250",nodes=nodes(n2=[1000,250,0]))
add("NODEZ","Base with node 2 moved 250 in Z",nodes=nodes(n2=[1000,0,250]))
add("REFZ","Base with the third node along Z",nodes=nodes(n99=[0,0,1000]))
add("NEG","Negative and fractional positions",nodes=[[1,-1500.5,-250.25,-75.125],[2,-500.5,-250.25,-75.125],[99,-1500.5,-1250.75,-75.125]])
add("BIG","Very large numbers",nodes=[[1,0,0,0],[2,25000000,0,0],[99,0,1000000,0]],sections={"Bar A":straight(["7.5e15","8.25e18","9.125e19","6.5e17"])},loads=[[2,0,-125000000,0,0,0,0]])
add("SMALL","Very small numbers",nodes=[[1,0,0,0],[2,"0.00125",0,0],[99,0,"0.001",0]],sections={"Bar A":straight(["0.00075","2.5e-7","3.5e-7","4.5e-8"])},loads=[[2,0,"-0.000015",0,0,0,0]])
add("EIZ","Base with another EIz",sections={"Bar A":straight(["1e8","2e10","9e10","4e10"])})
add("NONAME","Base with a section that has no name",sections={"!a":straight()},elements=[[1,2,99,"!a"]])
add("SPARE","Base with a second definition that no beam uses",spare=["Spare"])
add("SNAME","Base with an odd section name",sections={"R\u00e4ng 40x60 (3 mm) #2 / old":straight()},elements=[[1,2,99,"R\u00e4ng 40x60 (3 mm) #2 / old"]])
add("TAPERED","Base with a tapered beam",sections={"Bar T":TAP},elements=[[1,2,99,"Bar T"]])
add("PINNED","Base with a pinned beam and four unequal joints",sections={"Bar P":PIN},elements=[[1,2,99,"Bar P"]])
T={"title":"","nodes":[[1,0,0,0],[2,1000,0,0],[3,1000,800,0],[99,0,0,1000]],"sections":{"Bar A":straight()},
   "elements":[[1,2,99,"Bar A"],[2,3,99,"Bar A"]],"bounds":[[1,F]],"loads":[[3,50,0,0,0,0,0]]}
add("TWOBEAM","Two beams of one section",base=T)
add("TWOSEC","Two beams of two sections",base=T,sections={"Bar A":straight(),"Bar B":straight(["1.5e8","2.5e10","3.5e10","4.5e10"])},elements=[[1,2,99,"Bar A"],[2,3,99,"Bar B"]])
add("MIXED","A straight beam and a tapered and a pinned one",base=T,nodes=[[1,0,0,0],[2,1000,0,0],[3,1000,800,0],[4,2000,800,0],[99,0,0,1000]],
    sections={"Bar A":straight(),"Bar T":TAP,"Bar P":["pinned"]+V+["1","0","1","0"]},elements=[[1,2,99,"Bar A"],[2,3,99,"Bar T"],[3,4,99,"Bar P"]],bounds=[[1,F],[4,F]],loads=[[3,50,-70,0,0,0,0]])
add("HINGE","Base with a hinge and a second support",bounds=[[1,["fix","fix","fix","fix","free","free"]],[2,["free","fix","fix","free","free","free"]]],loads=[[2,0,0,0,0,0,5000]])
add("PUSH","Base with a support that is moved",bounds=[[1,F],[2,["2.5","-3.75","free","free","free","0.01"]]],loads=[[2,0,0,0,0,0,0]])
add("ZEROB","Base with a typed zero for a support",bounds=[[1,F],[2,["free",0,"free","free","free","free"]]])
add("LOAD6","Base with all six kinds of load",loads=[[2,11,-22,33,-44,55,-66]])
add("LOAD2","Base with loads on two nodes",loads=[[1,5,0,0,0,0,0],[2,0,-100,0,0,0,0]])
add("NOLOAD","Base with a load of nothing",loads=[[2,0,0,0,0,0,0]])
add("LOADSCI","Base with very large and very small loads",loads=[[2,"12500000","-0.00035","123456789","-1.5e-9","2.5e12",0]])
add("TMULTI","First line of the title\nsecond line\nthird line")
add("TACCENT","\u00fcber-Br\u00fccke: fa\u00e7ade \u00b145\u00b0 10 \u00b5m (na\u00efve)")
add("TLONG"," ".join("word%02d"%i for i in range(1,41)))
add("TEMPTY","")
add("IDLONG","Node numbers with five digits",nodes=[[12345,0,0,0],[67890,1000,0,0],[99999,0,1000,0]],elements=[[12345,67890,99999,"Bar A"]],bounds=[[12345,F]],loads=[[67890,0,-100,0,0,0,0]])
add("IDZERO","Node numbers 0 and negative",nodes=[[0,0,0,0],[-5,1000,0,0],["0.125",0,1000,0]],elements=[[0,-5,"0.125","Bar A"]],bounds=[[0,F]],loads=[[-5,0,-100,0,0,0,0]])
D={"dynamic":True,"loads":[]}
add("DBASE","One mass that moves in Y",mass=[[2,"Y",0.05,0,0,0]],**D)
add("DZ","One mass that moves in Z",mass=[[2,"Z",0.05,0,0,0]],**D)
add("DALL","One mass that moves all six ways",mass=[[2,"XYZxyz",0.05,300,500,900]],**D)
add("DCEN","The same mass with its centre off the node",mass=[[2,"XYZxyz",0.05,300,500,900,1100,50,-25]],**D)
add("DTWO","Two masses",base=T,mass=[[2,"XYZ",0.02,0,0,0],[3,"XYZ",0.035,0,0,0]],**D)
M={"title":"","nodes":[[30,0,0,0],[10,2000,0,0],[20,1000,0,0],[5,1000,700,0],[99,0,0,1000]],"sections":{"Bar A":straight()},
   "elements":[[20,10,99,"Bar A"],[5,20,99,"Bar A"],[30,20,99,"Bar A"]],"bounds":[[30,F],[10,["fix","fix","fix","free","free","free"]]],"loads":[[5,40,-60,0,0,0,0]]}
add("MESS","Nodes and beams typed out of order",base=M)
add("DIDS","Dynamic with node numbers that differ from their places",nodes=[[200,0,0,0],[100,1000,0,0],[99,0,1000,0]],elements=[[200,100,99,"Bar A"]],bounds=[[200,F]],mass=[[100,"Y",0.05,0,0,0]],**D)
# a floor of 11 x 11 nodes: 121 nodes and 220 beams
g=[[i+11*j+1,500*i,0,500*j] for j in range(11) for i in range(11)]+[[999,0,100000,0]]
e=[[i+11*j+1,i+11*j+2,999,"Bar A"] for j in range(11) for i in range(10)]+[[i+11*j+1,i+11*j+12,999,"Bar A"] for j in range(10) for i in range(11)]
add("GRID","A floor grid of 121 nodes and 220 beams",nodes=g,elements=e,bounds=[[n,["fix","fix","fix","free","free","free"]] for n in (1,11,111,121)],loads=[[61,0,-1000,0,0,0,0]])
for n,m in S.items(): json.dump(m,open("m/%s.json"%n,"w"))
