# name on the 8.3 floppy, published name, macro body (bytes or str), what is in it
P='2 setpen 1 setdash\n'
base='80 60 moveto 130 60 lineto\n'
T=P+'10 scalefont 20 60 moveto '
S=[]
def a(s,n,m,d,pair=''): S.append((s,n,m,d,pair))
a('EMPTY','empty','',"Nothing. A new A4 sheet saved at once.")
a('LINE','line',P+base,"Base: line (80,60)-(130,60) mm, pen 0.35, solid, layer 1.")
a('DIAG','line-diagonal',P+'80 60 moveto 130 90 lineto\n',"Line (80,60)-(130,90).",'line: end Y')
a('LINE2','line-two',P+base+'80 80 moveto 130 80 lineto\n',"Lines (80,60)-(130,60) and (80,80)-(130,80).",'line: second line')
for n,w,l in ((0,'hairline','hairline'),(1,'025','0.25 mm'),(3,'050','0.50 mm'),(4,'070','0.70 mm')):
    a('PEN%d'%n,'line-pen-'+w,'1 setdash %d setpen\n'%n+base,"The base line with `%d setpen` (%s)."%(n,l),'line: width')
for n in (0,2,3,4,5,6,7,8):
    a('DASH%d'%n,'line-dash-%d'%n,'2 setpen %d setdash\n'%n+base,"The base line with `%d setdash`."%n,'line: pattern')
a('POPEN','polyline-open',P+'40 40 moveto 100 40 lineto 100 80 lineto 60 100 lineto\n',"Open chain (40,40) (100,40) (100,80) (60,100).")
a('PCLOSE','polyline-closed',P+'40 40 moveto 100 40 lineto 100 80 lineto 60 100 lineto closepath\n',"The same chain closed with `closepath`.",'polyline-open: closing leg')
a('BOX','rectangle',P+'40 40 moveto 100 80 box\n',"`box` from (40,40) to opposite corner (100,80).")
a('RBOX','rectangle-relative',P+'40 40 moveto 100 80 rbox\n',"`rbox` from (40,40), 100 x 80 mm.",'rectangle: size given relative')
a('CIRCLE','circle',P+'80 60 moveto 30 circle\n',"Circle, centre (80,60), radius 30.")
a('ARC','arc-ccw',P+'80 60 30 0 90 arc\n',"`80 60 30 0 90 arc` (counterclockwise on screen).")
a('ARCN','arc-cw',P+'80 60 30 0 90 arcn\n',"`80 60 30 0 90 arcn`: the same numbers, clockwise.",'arc-ccw: direction')
a('ARCWRAP','arc-across-0',P+'80 60 30 315 45 arc\n',"`80 60 30 315 45 arc`. Asked to cross 0 degrees; BeckerCAD stores 315 and 45 and draws the 270 degree arc between them, open to the right.")
a('ARCOVER','arc-past-360',P+'80 60 30 315 405 arc\n',"`80 60 30 315 405 arc`, the end written past 360.",'arc-across-0: end angle')
a('ELLIPSE','ellipse',P+'80 60 moveto 35 20 ellipse\n',"Ellipse, centre (80,60), radii 35 x 20.")
a('ELLTALL','ellipse-tall',P+'80 60 moveto 20 35 ellipse\n',"Ellipse, centre (80,60), radii 20 x 35.",'ellipse: radii swapped')
a('NEG','line-negative',P+'-10 -20 moveto 30 40 lineto\n',"Line (-10,-20)-(30,40), partly off the sheet.")
a('DECIMAL','line-decimals',P+'80.1234 60.4567 moveto 130.9999 60.0005 lineto\n',"Line (80.1234,60.4567)-(130.9999,60.0005).",'line: fractions')
a('BIG','line-huge',P+'1000 2000 moveto 100000 50000 lineto\n',"Line (1000,2000)-(100000,50000), far off the sheet.")
a('TINY','line-tiny',P+'80 60 moveto 80.001 60 lineto\n',"Line 0.001 mm long from (80,60).")
a('TEXT','text',T+'(ABC) show\n',"`ABC`, 10 mm, at (20,60).")
a('TEXT5','text-5mm',P+'5 scalefont 20 60 moveto (ABC) show\n',"`ABC`, 5 mm, at (20,60).",'text: height')
a('TEXTACC','text-accents',T.encode()+b'(\x81\x82\x84\x94\x9a\x8e\x99) show\n',"Atari characters 0x81 0x82 0x84 0x94 0x9A 0x8E 0x99 (u e a o U A O with accents), 10 mm.")
a('TEXTLONG','text-long',P+'3.5 scalefont 10 60 moveto\n(THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG 0123456789) show\n',"The pangram with digits, 3.5 mm, at (10,60).")
a('TEXTEMPT','text-empty',P+base+'10 scalefont 20 100 moveto () show\n',"The base line, then `() show` of an empty string.",'line: empty string')
a('ASCII1','text-ascii-digits',P+'5 scalefont 10 30 moveto\n( !"#$&\'*+,-./0123456789:;<=>?) show\n',"Space, punctuation and digits, 5 mm, at (10,30).")
a('ASCII2','text-ascii-upper',P+'5 scalefont 10 45 moveto\n(@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_) show\n',"@, A-Z and [\\]^_, 5 mm, at (10,45).")
a('ASCII3','text-ascii-lower',P+'5 scalefont 10 60 moveto\n(`abcdefghijklmnopqrstuvwxyz{|}~) show\n',"`, a-z and {|}~, 5 mm, at (10,60).")
a('TPEN','text-pen-070','4 setpen 1 setdash\n10 scalefont 20 60 moveto (ABC) show\n',"The `ABC` text with `4 setpen` (0.70 mm).",'text: pen')
a('MANY','many-lines',P+''.join('%d %d moveto %d %d lineto\n'%(10+i%20*13,10+i//20*12,20+i%20*13,18+i//20*12) for i in range(300)),"300 lines: line i runs from (10+13c,10+12r) to (20+13c,18+12r), c = i mod 20, r = i div 20.")
a('MIX','mix',P+'20 20 moveto 200 150 box\n60 60 moveto 25 circle\n150 70 moveto 35 20 ellipse\n100 130 30 200 340 arc\n1 setpen 3 setdash 30 120 moveto 90 140 lineto\n2 setpen 1 setdash 7 scalefont 100 40 moveto (Mix) show\n',"Box (20,20)-(200,150); circle (60,60) r25; ellipse (150,70) 35x20; arc (100,130) r30 200-340; 0.25 mm pattern-3 line (30,120)-(90,140); `Mix` 7 mm at (100,40).")
BY={x[0]:x for x in S}
