exec(open(__import__('os').path.expanduser('~/work/3d-zeichnen-atari-data/s2/lib.py')).read())
t=T()
def learn(x,y,z):
    d('home'); d(f'm:{x},120'); w(.8); d(f'c:{x},120'); w(.5); d(f'm:100,{y+19}'); w(.8); d(f'c:100,{y+19},3'); w(.5); d(f'm:{320+z},120'); w(.8); d(f'c:{320+z},120'); w(1.5)
    px=screen()
    for row,v in enumerate((x,y,z)):
        for c,ch in enumerate(f'{v:03d}'):
            k=glyph(px,c,row)
            if t.get(k,ch)!=ch: print('clash',ch,t[k],(x,y,z))
            t[k]=ch
    d(f's:learn_{x}')
learn(50,81,123); learn(46,79,94); learn(167,184,269)
json.dump(t,open(TF,'w')); print(sorted(t.values()))
