from lib import *
C=(1500,1500,2300,1500); A=(2000,2000,3200,2000)
def lineset(t,a,*s):
    def f(): line(*s); tool(t); put(*a)
    return f
make('CIRC01',lineset('circle',C)); make('CIRC03',lineset('circle',C,3)); make('CIRC05',lineset('circle',C,0,3))
make('ARCEND',lineset('arc',A,0,0,0,1)); make('ARCBEG',lineset('arc',A,0,0,1,0))
make('LINE01',lineset('line',(1000,1000,3000,2000),0,0,0,1)); make('LINE02',lineset('line',(3000,2000,1000,1000),0,0,0,1))
