import subprocess,zlib,sys,json
D='~/work/dyoh-land/film/'
def h(p):
    c=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',D+p+'.avi','-vf',"select='not(mod(n\\,2))'",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE,bufsize=10**7)
    o=[]
    while True:
        d=c.stdout.read(704*228*3)
        if len(d)<704*228*3: break
        o.append(zlib.crc32(d))
    json.dump(o,open(D+p+'.hash','w')); print(p,len(o))
h(sys.argv[1])
