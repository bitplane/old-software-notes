from sums import *
C=[(1,8.2,312.4),(1,76.45,268.15),(2,21.3,214.6),(3,9.15,176.25)]
P=[(1000,1000)]
for c,a,d in C: P.append(go(P[-1],az(c,a),d))
a,d=inv(P[4],P[0]); print('closing course',brg(a),round(d,3))
for i,p in enumerate(P): print(i+1,'%.4f %.4f'%p)
A=area(P); T1=area(P[:3]); print('area',A,A/43560,'half',A/2,'triangle 1 2 3',T1,'rest',A/2-T1)
b=inv(P[2],P[3])[0]; base=inv(P[0],P[2]); need=A/2-T1; h=2*need/base[1]; s=h/abs(math.sin(math.radians(b-base[0]))); X=go(P[2],b,s); print('X',X,'from 3',s,'of 214.6; 1 to X',brg(inv(P[0],X)[0]),inv(P[0],X)[1]); print(area([P[0],P[1],P[2],X]),area([P[0],X,P[3],P[4]]))
# measured course back, rounded and a little off
F=go(P[4],az(4,todms(0) and 0) if 0 else a,d)
