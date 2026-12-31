# now.py NAME [AVI] : newest picture of the running AVI, and the emulator's speed
import sys,time,os
name=sys.argv[1]; avi=sys.argv[2] if len(sys.argv)>2 else 'probe.avi'
W='~/work/dynacadd-atari/'
src=open(W+'tools/emu.py').read().split('class Emu')[0]; exec(src)
W='~/work/dynacadd-atari/'
a=Avi(W+'run/'+avi); n=a.n(); time.sleep(2); m=a.n(); print(m,round((m-n)/2),'per s')
open(W+'run/shots/'+name+'.png','wb').write(a.png(m-1))
