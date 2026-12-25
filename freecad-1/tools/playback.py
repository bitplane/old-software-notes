from mk import *
import subprocess
fresh(); open_("TREADLEH"); fm("View/Tilt Rotate World","w:1","dn:414,369","mv:418,372","mv:428,380","mv:440,392","mv:452,400","up:452,400","w:1","shot:pic_tilted")
fm("Simulation/Animation","w:1","1320,107","w:.6","1320,107","w:1")
r=subprocess.run("ffmpeg -y -loglevel error -f x11grab -framerate 60 -video_size 610x420 -t 6 -i :631.0+114,164 -c:v libx264 -crf 0 -preset ultrafast shots/play3.mkv && ffmpeg -loglevel error -i shots/play3.mkv -f framemd5 - | grep -v '^#' | awk '{print $NF}' > shots/play3.md5",shell=True,cwd=H)
L=open(H+"shots/play3.md5").read().split(); runs=[]; 
for x in L:
    if runs and runs[-1][0]==x: runs[-1][1]+=1
    else: runs.append([x,1])
from collections import Counter
print(len(L),"frames",len(runs),"changes",sorted(Counter(n for _,n in runs).items()))
fm("180,129","w:.3","View/Tilt Rotate World","w:.6","dn:414,369","mv:410,360","mv:400,345","w:.3","shot:pic_play1","mv:385,330","w:.3","shot:pic_play2","up:385,330","1320,131","w:.5","1320,131")
