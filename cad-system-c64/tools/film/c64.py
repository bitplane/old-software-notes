"""Drives VICE one frame at a time through its binary monitor: joystick and keys are set between frames, every filmed frame is
kept, so the film runs in the C64's own time however busy the computer is. Runs inside tools/sandbox."""
import os,socket,struct,subprocess,time,sys,json
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append('/usr/lib/python3/dist-packages')
import numpy as np
UP,DOWN,LEFT,RIGHT,FIRE=1,2,4,8,16
class C64:
    def __init__(s,disk,data,boot='boot',port=6502,extra=()):
        r=W+'/roms/'
        open(W+'/vicerc','w').write('[Version]\nConfigVersion=3.9\n\n[C64SC]\n')
        s.p=subprocess.Popen(['x64sc','-config',W+'/vicerc','+confirmonexit','-ntsc','-controlport2device','37','-kernal',r+'kernal-901227-03.bin','-basic',r+'basic-901226-01.bin',
         '-chargen',r+'chargen-901225-01.bin','-dos1541',r+'dos1541-325302-01+901229-05.bin','-drive8type','1541','-drive9type','1541','-drive8truedrive','-drive9truedrive',   # drive 9 answers at once; drive 8 after fastdisk()
         '+sound','-warp','-binarymonitor','-binarymonitoraddress','ip4://127.0.0.1:%d'%port,
         '-9',data,*extra,'-autostart',disk+':'+boot],stdout=open(W+'/vice.log','w'),stderr=subprocess.STDOUT,stdin=subprocess.DEVNULL,cwd=W)
        for i in range(120):
            try: s.k=socket.create_connection(('127.0.0.1',port),timeout=60); break
            except OSError: time.sleep(.5)
        else: raise SystemExit('no monitor')
        s.k.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
        s.id=0; s.n=0; s.stopped=False; s.rec=None; s.on=None; s.last=None
        a=s.cp('RL == $00'); b=s.cp('RL == $80'); s.cps=[a,b]; s.en(b,0)
        s.cmd(0xaa); s._stop(); s.joy(0)
    def _rd(s,n):
        b=bytearray()
        while len(b)<n:
            c=s.k.recv(n-len(b))
            if not c: raise SystemExit('VICE gone')
            b+=c
        return bytes(b)
    def _msg(s):
        h=s._rd(12); l,t,e,i=struct.unpack('<IBBI',h[2:12]); return t,e,i,s._rd(l)
    def cmd(s,c,body=b''):
        s.id+=1; s.k.sendall(struct.pack('<BBIIB',2,2,len(body),s.id,c)+body)
        while 1:
            t,e,i,b=s._msg()
            if i==s.id:
                if e: raise RuntimeError('cmd %x err %x'%(c,e))
                return b
    def post(s,c,body=b''):
        """a command whose answer nobody waits for"""
        s.id+=1; s.q=getattr(s,'q',b'')+struct.pack('<BBIIB',2,2,len(body),s.id,c)+body
        if c==0xaa: s.k.sendall(s.q); s.q=b''
    def cp(s,cond):
        b=s.cmd(0x12,struct.pack('<HHBBBB',0,0xffff,1,1,4,0)); n=struct.unpack('<I',b[:4])[0]
        s.cmd(0x22,struct.pack('<IB',n,len(cond))+cond.encode()); return n
    def en(s,n,v): s.cmd(0x15,struct.pack('<IB',n,v))
    def _stop(s):
        while 1:
            t,e,i,b=s._msg()
            if t==0x62: return
    def mem(s,a,n,sp=0): return s.cmd(1,struct.pack('<BHHBH',0,a,a+n-1,sp,0))[2:]
    def res(s,n,v): s.cmd(0x52,bytes([1,len(n)])+n.encode()+bytes([4])+struct.pack('<I',v))
    def fastdisk(s,on=1):
        """loads from the program disk take no time from here on: the film leaves the waiting out anyway. 0: the real drives again"""
        for d in '89': s.res('Drive%sTrueEmulation'%d,1-on); s.res('VirtualDevice'+d,on)
        s.frame(5 if on else 150)
    def dump(s,f): s.cmd(0x41,bytes([1,1,len(f)])+f.encode())
    def undump(s,f): s.cmd(0x42,bytes([len(f)])+f.encode()); s.en(s.cps[1],0); s.en(s.cps[0],1); s.cmd(0xaa); s._stop()
    def raw(s):
        b=s.cmd(0x84,bytes([1,0])); fl=struct.unpack('<I',b[:4])[0]
        w,h,ox,oy,iw,ih=struct.unpack('<6H',b[4:16]); s.geo=(w,h,ox,oy,iw,ih)
        a=np.frombuffer(b,np.uint8,offset=8+fl); a=np.concatenate([a,np.zeros(w*h-len(a),np.uint8)]).reshape(h,w)
        return a[oy-12:oy+213,ox-32:ox+352]      # 384x225: the 320x200 screen with its border (32,12 is the screen's corner)
    def pal(s):
        b=s.cmd(0x91,b'\1'); n=struct.unpack('<H',b[:2])[0]; o=2; r=[]
        for i in range(n): r.append(tuple(b[o+1:o+4])); o+=1+b[o]
        return r
    def joy(s,v): s.cmd(0xa2,struct.pack('<HH',1,255-v))
    def key(s,t): s.cmd(0x72,bytes([len(t)])+t)
    def frame(s,k=1):
        for _ in range(k):
            for a,b in ((0,1),(1,0)):
                s.post(0x15,struct.pack('<IB',s.cps[a],0)); s.post(0x15,struct.pack('<IB',s.cps[b],1)); s.post(0xaa); s._stop()
            s.n+=1
            if s.on: s.on(s)
    def png(s,name):
        from PIL import Image
        Image.fromarray(np.array(s.pal(),np.uint8)[s.raw()]).save(W+'/shots/%s.png'%name)
    def quit(s):
        try: s.cmd(0xbb)
        except (SystemExit,OSError): pass
        try: s.p.wait(20)
        except subprocess.TimeoutExpired: s.p.kill()
