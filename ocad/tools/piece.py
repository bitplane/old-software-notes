#!/usr/bin/env python3
# piece.py - the practice piece: a camp site, drawn by mouse in a window that is not maximised. Prints "#name" before each step
S={n:i for i,n in enumerate(open('/tmp/ocad-learn/order.txt').read().split())}
T=dict(obj=508,point=534,curve=566,ellipse=591,circle=616,right=640,straight=667,free=690)
sy=lambda n:f"{901+23*(S[n+'.0']%5)},{109+23*(S[n+'.0']//5)}"
tl=lambda t:f"{T[t]},83"
G=lambda *p:'G:'+':'.join(p)
D=lambda a,b:f'D:{a}:{b}'
END='g:33,-24'
P=[('road',[sy('205'),tl('curve'),G('-32,-6','-24,-2'),G('-10,-4','-2,-4'),G('14,2','22,8'),G('32,10','38,10'),END]),
('second road',[sy('205'),tl('straight'),G('2,-22','2,18'),END]),
('redraw',['k:alt+v','k:r']),
('pond',[sy('304'),tl('curve'),G('-28,8','-28,14'),G('-18,16','-12,16'),G('-12,8','-12,4'),G('-20,4','-26,4'),G('-28,8','-28,10'),END]),
('field',[sy('301'),tl('straight'),G('8,-20','28,-20','28,-4','8,-8','8,-20'),END]),
('fence',[sy('208'),G('8,-20','28,-20','28,-4','8,-8','8,-20'),END]),
('gap in fence',[tl('obj'),'g:18,-20','483,83',D('16,-20','20,-20')]),
('pitches',[sy('302'),tl('right')]+sum([[G(f'{x},-14',f'{x+3},-14'),G(f'{x+3},-14',f'{x+3},-18'),END] for x in(10,15,20)],[])),
('trees',[sy('102'),tl('straight'),'g:-8,8','g:-6,12','g:-9,16','g:12,14','g:16,16','g:20,18']),
('taps',[sy('101'),'g:-6,-10','g:12,-10']),
('opening',[tl('obj'),'g:2,-12','483,83',D('2.88,-17','2.88,-13')]),
('hut',[sy('303'),tl('right'),G('-20,-12','-12,-10'),G('-12,-10','-10.6,-16'),END]),
('text',[sy('401'),tl('straight'),'g:-32,-22','t:Camp field',tl('obj')]),
('line text',[sy('406'),tl('curve'),G('-26,17','-23,19'),G('-10,17','-7,14'),END,'win:Edit Line Text','t:Duck pond','k:Return']),
('frame',[sy('501'),D('-34,-24','32,23')]),
('bed line',[sy('203'),tl('free'),'free:-30,-14:-27,-13:-25,-15:-23,-18:-19,-19:-15,-19']),
('redraw 2',['k:alt+v','k:r']),
]
import sys
if __name__=='__main__':
    for n,w in P: print('#'+n); print('\n'.join(w))
