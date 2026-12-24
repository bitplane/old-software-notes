# heads.py - on EMU_HOST: measures head depths and nozzles in the program's own PCX pictures (black lines on white)
import sys,struct; from PIL import Image
def lines(n):
    im=Image.open(f'c/PVDEMO/{n}.PCX').convert('L'); return im
def standing(n):
    im=lines(n); W,H=im.size; p=im.load(); blk=lambda x,y:p[x,y]<128
    # the longest level lines are the seams
    seams=[]
    for y in range(20,H-4):
        x=20; best=(0,0)
        while x<560:
            if blk(x,y):
                s=x
                while x<560 and blk(x,y): x+=1
                if x-s>best[0]: best=(x-s,s)
            x+=1
        if best[0]>60: seams.append((y,best[0],best[1]))
    return im,seams
for n in sys.argv[1:]:
    im,s=standing(n); print(n,[a for a in s][:12]); p=im.load()
    y0,w,x0=s[0]; cx=x0+w//2; col=[y for y in range(16,476) if p[cx,y]<128]; print('  middle column black at',col[:4],col[-6:], 'ruler col', [ (x,sum(p[x,y]<128 for y in range(30,470))) for x in range(560,638) if sum(p[x,y]<128 for y in range(30,470))>200])
