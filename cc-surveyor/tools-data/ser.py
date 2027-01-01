from d import *
exec(open(D+'/plot.py').read().split("V=dict")[0])
def size(p): return os.path.getsize(D+'/'+p) if os.path.exists(D+'/'+p) else 0
import shutil
for e in ('CCC','LAY'): shutil.copy(S+'EVERY.'+e,S+'SSERIAL.'+e)
fresh('plot'); s.open('SSERIAL'); scale(40); sheet('A ')
a=size('com.txt'); menu('p','Pen plot'); s.key('y'); time.sleep(8)
print('serial',size('com.txt')-a); open(D+'/out/every-serial.plf','wb').write(open(D+'/com.txt','rb').read()[a:]); s.esc(3)
menu('s','Config print'); s.pick('Epson LQ'); s.esc(3); menu('p','paper W'); s.say(8); s.esc(3)
a=size('lpt.txt'); menu('p','Dot plot'); time.sleep(.5); s.key('y'); time.sleep(8); s.key('n'); time.sleep(2)
print('printer',size('lpt.txt')-a); open(D+'/out/every-dot.prn','wb').write(open(D+'/lpt.txt','rb').read()[a:])
