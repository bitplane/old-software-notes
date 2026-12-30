"""stop film.py after the scene named in argv[1], or at the time argv[2] (HH:MM:SS), and save the drawing as engine-part.4d"""
import subprocess,time,sys
O=sys.argv[3]
while time.strftime('%H:%M:%S')<sys.argv[2] and sys.argv[1] not in open(O).read(): time.sleep(.5)
done=sys.argv[1] in open(O).read()
p=subprocess.run(['pgrep','-f','python3 -u film.py '+sys.argv[4]],capture_output=True,text=True).stdout.split()
print('film.py pids',p,'scene finished',done)
for q in p: subprocess.run(['kill',q])
if done:
    from ui import *
    time.sleep(1)
    M(150,130,106); click(153,118); click(323,266); put('engine-part.4d',16); click(358,284); time.sleep(4); raw('part')
