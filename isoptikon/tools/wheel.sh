cd ~/tmp/isoptikon-learn; export BOX=free PATH=$HOME/tmp/isoptikon-learn/tools:$PATH DISPLAY=:651
fresh
t0=$SECONDS
SP=$(python3 -c "
import math
for i in range(12):
    a=math.radians(30*i); print('seg D:%.2f,%.2f:%.2f,%.2f w:1'%(math.cos(a),math.sin(a),4.4*math.cos(a),4.4*math.sin(a)) if 0 else 'seg D:%.2f,%.2f:%.2f,%.2f w:1'%(math.cos(a),math.sin(a),5*math.cos(a),5*math.sin(a)),end=' ')")
iso new off fill:no frame:navy textcol:black wid:2 style:0 par:16=12 w:2 c3pt w:1 D:-4,3:0,5 w:1 D:1,1:3,4 w:2 divide w:1 K:0,-5 w:2 circle w:1 D:0,0:1,0 w:2 divide w:1 K:0,-1 w:2 $SP
iso DelMarks w:1; echo "spokes at $((SECONDS-t0)) s"
iso circle w:1 D:0,0:0.3,0 w:1 Text w:1 D:-7,-5:-3.5,-6 "t:12 spokes, rim 10 across" w:1 off
echo "finished at $((SECONDS-t0)) s"
iso save:WHEEL view:WHEEL Emf D:-7.2,5.6:7.4,-5.9 w:.7 ex:WHEEL.emf
fresh
iso new "CV:Real a = 3, b = 1.5; Point Oval(Real t) = (a*cos(t), b*sin(t));|0|2*pi|48|10|" w:.5 Select K:6,5 w:1 KK:0,1.5 w:.6 wide:s1
echo done
