from lib import *
# fillable kinds: rounded rectangle, ellipse, elliptic slice; without and with pattern 22
R=(500,500,2500,1700); El=(1500,1200,2500,1700); EP=(2000,1500,3200,2000)
def filled(t,a,c,r):
    def f(): tool(t); fill(c,r); put(*a)
    return f
make('RNDF00',one('fround',R)); make('RNDF22',filled('fround',R,4,4))
make('ELLF00',one('fellipse',El)); make('ELLF22',filled('fellipse',El,4,4))
make('EPIF00',one('epie',EP)); make('EPIF22',filled('epie',EP,4,4))
