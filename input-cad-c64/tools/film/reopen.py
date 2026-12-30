# after a fresh start of the emulator: load the program, then the saved drawing; picture in shots/reopen.png
import engine
from engine import *
engine.K.update(QUOTE=0x22,SLASH=0x2f)
e=Eng(None,True); e.do('t:load QUOTE t:cad_v4 SLASH STAR QUOTE COMMA t:8 RET w:.8'); e.free(0xcc,0); e.do('w:.6 t:run RET')
e.free(0x314,0x88); e.m.snap('reopen.vsf'); e.close(); e.m.s.close()
e=Eng('reopen.vsf'); e.do('w:.5 S w:.5 N t:coffee_line RET w:.5 L w:.9'); e.disk(); e.do('STOP w:.5 Z w:.5 RET w:2'); e.shot('reopen'); e.close(); print('done')
