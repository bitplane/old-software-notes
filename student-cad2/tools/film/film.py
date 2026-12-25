"""film.py NAME [LAST] - on the emulator machine: films the hall being drawn into ~/tmp/student-cad2-film/rec/NAME.mkv, with the time of every movement in NAME.json"""
import sys,os,time,json,subprocess
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import h
R=os.path.expanduser('~/tmp/student-cad2-film/rec/'); n=sys.argv[1]; sys.argv=['hall.py']+sys.argv[2:]; EV=[]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','x11grab','-framerate','30','-video_size','640x400','-draw_mouse','0','-i',h.DISP+'+0,0','-c:v','libx264','-preset','ultrafast','-qp','0','-pix_fmt','yuv444p',R+n+'.mkv'],stdin=subprocess.PIPE); time.sleep(1.5); t0=time.time()
real=h.do
def do(c):
    a=time.time()-t0; real(c); EV.append((round(a,2),round(time.time()-t0,2),c))
h.do=do
try: exec(compile(open(os.path.dirname(os.path.abspath(__file__))+'/hall.py').read(),'hall.py','exec'))
except SystemExit: pass
finally: time.sleep(2); p.communicate(b'q'); json.dump(EV,open(R+n+'.json','w'))
