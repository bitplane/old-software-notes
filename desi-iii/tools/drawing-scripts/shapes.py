new('Shapes')
def con(*p):      # answers the lists of a construction; p = what to choose, or a position
    for q in p:
        if '\\' in q: s.at(q)
        else: s.pick(q)
        time.sleep(.45)
def step(n): print(n,'|',s.say(),'|',s.menu()[:3],flush=True)
s.back('Rectangles','2 Opposite'); con('50\\50','110\\90'); step('rect')
s.back(); s.pick('Re',nth=1); time.sleep(.5); s.pick('Centre + Vertex'); time.sleep(.5); con('3','150\\70','170\\70'); step('triangle')
s.back(); s.pick('Re',nth=1); time.sleep(.5); s.pick('Centre + Vertex'); time.sleep(.5); con('6','220\\70','250\\70'); step('hexagon')
for k,y,d in (('Circle',150,None),('Arc',200,'Counter'),('Sector',250,'Counter'),('Segment',300,'Clockwise')):
    s.back('Circle arcs','Centre + Point'); con(f'80\\{y}',f'100\\{y}'); s.until('CONSTRUCTIONS'); s.pick(k); time.sleep(.5)
    if d: con(f'100\\{y}',f'80\\{y+20}',d)
    step(k)
for k,y,d in (('Ellipse',150,None),('Arc',200,'Counter'),('Sector',250,'Counter'),('Segment',300,'Clockwise')):
    s.back('Elliptical','Centre + Apex'); con(f'200\\{y}',f'240\\{y+0}',f'200\\{y+20}'); step('e'); s.until('CONSTRUCTIONS'); s.pick(k); time.sleep(.5)
    if d: con(f'240\\{y}',f'200\\{y+20}',d)
    step('ell '+k)
shot('shapes')
