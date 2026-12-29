# tools/box timeout N python3 -I .../scripts/cad.py ACTION...   drive INPUT-CAD through VICE's monitor keybuf.
#   KEY[*n]  t:text  s:shot  w:sec  x:xkeysym  m:monitor-command  boot:DISK  quit
import socket, sys, os, subprocess, time, re
W=os.path.expanduser('~/work/input-cad-c64'); os.chdir(W); env=dict(os.environ,DISPLAY=':160')
K=dict(RIGHT=0x1d,DOWN=0x11,LEFT=0x9d,UP=0x91,HOME=0x13,CLR=0x93,RET=0x0d,STOP=0x03,F1=0x85,F3=0x86,F5=0x87,F7=0x88,
 F2=0x89,F4=0x8a,F6=0x8b,STEP=0x5f,SPACE=0x20,DEL=0x14,UPARROW=0x5e,RVSON=0x12,RVSOFF=0x92,SH1=0x21,SH2=0x22,SH3=0x23,
 SH4=0x24,SH5=0x25,SH6=0x26,SH7=0x27,SH8=0x28,SH9=0x29,PLUS=0x2b,MINUS=0x2d,STAR=0x2a,DOT=0x2e,COMMA=0x2c,SHH=0xc8,SHS=0xd3,SHE=0xc5)
def mon(*c):
    s=socket.socket(socket.AF_UNIX); s.connect(W+'/scripts/mon.sock'); s.sendall('\n'.join(c).encode())
    s.shutdown(socket.SHUT_WR); out=b''
    while True:
        d=s.recv(65536)
        if not d: break
        out+=d
    s.close(); return out.decode(errors='replace')
def feed(code):
    mon('keybuf \\x%02x'%code)
    for i in range(60):
        time.sleep(.12)
        m=re.search(r':00c6\s+([0-9a-f]{2})',mon('m 00c6 00c6'))
        if m and m.group(1)=='00': break
    time.sleep(.25)
def win():
    return subprocess.check_output(['xdotool','search','--name',r'VICE \(C64SC\)'],env=env,text=True).split()[0]
def shot(n):
    time.sleep(.6); subprocess.run(['import','-window',win(),'-crop','720x544+0+0','+repage','shots/%s.png'%n],env=env)
shots=[]
for a in sys.argv[1:]:
    k,_,v=a.partition(':')
    if k=='t':
        for c in v: feed(ord(c.upper()))
    elif k=='s': shot(v); shots.append('shots/%s.png'%v)
    elif k=='w': time.sleep(float(v))
    elif k=='m': print(mon(v))
    elif k=='x':
        subprocess.run(['xdotool','windowfocus',win()],env=env); time.sleep(.2)
        subprocess.run(['xdotool','keydown',v,'sleep','0.5','keyup',v],env=env); time.sleep(1)
    elif k=='boot':
        if os.path.exists('scripts/mon.sock'):
            try: mon('quit'); time.sleep(4)
            except OSError: pass
            os.unlink('scripts/mon.sock') if os.path.exists('scripts/mon.sock') else None
        subprocess.run(['bash','scripts/startm.sh',v+':cad v4/*'],env=env)
        time.sleep(8); subprocess.run(['xdotool','windowfocus',win()],env=env)
    elif k=='quit': mon('quit'); time.sleep(3)
    else:
        name,_,n=a.partition('*')
        for i in range(int(n or 1)): feed(K[name] if name in K else ord(name.upper()))
if shots: subprocess.run(['montage','-label','%t','-geometry','360x272+3+3','-tile','4x']+shots+['out.png'],env=env)
