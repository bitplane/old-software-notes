fresh(); setp(t=1,s=2,c=(0,1)); val('plotscale',25); sett(font='Arial',size=18,tcol=0)
for v in range(3):
    for h in range(3): p=(20+45*h,85-30*v); P(p); sett(h=h,v=v); T(p,HN[h]+' '+VN[v])
sett(h=0,v=0); done('06JUST','the 9 text positions, each with a red x at the point given')
fresh(); sett(font='Arial',size=18,h=0,v=1)
for a in range(0,360,45): sett(angle=a); p=(60+round(10*math.cos(math.radians(a)),2),50+round(10*math.sin(math.radians(a)),2)); T(p,f'{a} deg')
sett(angle=-30); T((5,95),'minus 30'); sett(angle=22.5); T((95,10),'22.5'); sett(angle=0,h=0,v=0); done('07ANGLE','text at angles')
fresh()
for i,(f,s,z,u,k,c) in enumerate((('Arial','Regular',18,0,0,0),('Arial','Bold',18,0,0,1),('Arial','Italic',18,0,0,2),('Arial','Bold Italic',18,0,0,3),('Times New Roman','Regular',18,0,0,4),('Times New Roman','Bold',18,0,0,5),('Courier New','Regular',18,0,0,6),('Arial','Regular',18,1,0,7),('Arial','Regular',18,0,1,8),('Arial','Regular',18,1,1,9),('Arial','Regular',8,0,0,10),('Arial','Regular',36,0,0,11),('Arial','Regular',10,0,0,12),('Arial','Regular',10,0,0,13),('Arial','Regular',10,0,0,14))):
    sett(font=f,style=s,size=z,under=u,strike=k,tcol=c); T((5+64*(i//8),96-12*(i%8)) if i!=11 else (69,58),f'{f} {s} {z}'[:22] if z==18 else f'Size {z}')
sett(font='Arial',style='Regular',size=12,under=0,strike=0,tcol=0); done('08FONTS','fonts, styles, sizes, underline and strikeout, text colours')
