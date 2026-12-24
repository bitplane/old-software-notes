# names that every scene uses
C=(50.4,42.4)                       # near the middle; the snap does the rest
def turn(a,scale=None):
    cmd('c'); at(*C); edit('rotate'); at(*C,after=.35); sel(fmt(a)); key('Return',after=.25)
    if scale: edit('scale'); at(*C,after=.35); sel(fmt(scale)); key('Return',after=.25)
    cmd('v'); at(*C)
BLACK,BROWN,ORANGE,PALE,TEAL,RED,BLUE=(0,5),(1,4),(1,3),(1,0),(3,4),(0,1),(4,3)
