from mk import *
fresh(); open_("TREADLE2"); fm("Simulation/Animation","w:1",*["1320,155","w:.5"]*7,"shot:sh1","File/Save As","w:1","t:c:\\work\\PLAYED.asm","k:Return","w:2","shot:sh2")
L="EMPTY PART0 SKETCH0 RECTSK RECT RECTROT RECTZ CIRCLE ELLIPSE PLANEXZ PLANEYZ MOVED DENSITY USERMASS VELOCITY GRAVITY MARKERS JBASE JCYL JFIX JPLA JREV JSPH JTRA JUNI KINIJ FSPRING FGENERAL TSPRING TGENERAL MTRANS JREVG SWING SETTLED SLIDE SPRINGY TWIST CUTPART CUTUNDO CUTJOINT RESKETCH TREADLE1 TREADLE2 PLAYED".split()
fresh()
for n in L:
    try: open_(n); fm("w:.5","shot:ref_"+n); print(n,"opened",fm("dlg"),flush=True)
    except BaseException as e: print(n,"FAILED",e,flush=True); fresh()
