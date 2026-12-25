"""cable.py OUT - a serial cable: prints the name of a pseudo terminal, and writes what the emulator sends into OUT until killed (at most 4 hours)"""
import os,pty,sys,time,tty,select
m,s=pty.openpty(); tty.setraw(s); tty.setraw(m); print(os.ttyname(s),flush=True); t=time.time(); f=open(sys.argv[1],'ab',buffering=0)
while time.time()-t<14400:
    r,_,_=select.select([m],[],[],5)
    if r: f.write(os.read(m,65536))
