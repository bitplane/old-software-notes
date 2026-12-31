# mk.py NAME... > steps   (coordinates are pixels of the 704x231 emulator snapshot)
import sys
def menu(x, item): return [f"p {x} 23", "w 2", f"r {item[0]} {item[1]}", "w 4"]
FILE=120; EDIT=195; ADJ=285; TEXT=383; OBJ=470; OPT=605
def fm(y): return menu(FILE,(150,y))
def em(y): return menu(EDIT,(200,y))
def am(y): return menu(ADJ,(330,y))
def om(y): return menu(OPT,(520,y))
def tm(y): return menu(TEXT,(420,y))
def new(w=60,wi=0,d=40,di=0,h=14,hi=0):
    s=["oa n","w 8","c 351 135","w 8"]
    v=[w,wi,d,di,h,hi]
    for i,x in enumerate(v):
        s+=[f"t {x}"]
        if i<5: s+=["k Tab"]
    s+=[f"s _size","k Return","w 8"]
    return s
def save(n): return fm(83)+["w 5",f"t {n}","w 1","k Return","w 12",f"s {n}"]
PAL={}
for p,names in enumerate(['Window|PictureWindow|Door|Porch|Fence|Shed|Fountain',
 'Apple|Beech|Birch|Crabapple|PinkDogwood|SummerDogwood|Ginkgo|Hawthorn|Holly|HoneyLocust|JapMaple|RedMaple|PinOak|RedBud|Willow',
 'Ash|Catalpa|Cedar|Fir|Hemlock|Linden|Magnolia|Palm|AusPine|Plane|Spruce|SweetGum|TulipTree|Walnut',
 'Arrowwood|Barberry|Cotoneaster|Forsythia|Honeysuckle|Juniper|RoseOfSharon|Spirea|Yew',
 'Arborvitae|Cypress|JapHolly|Lilac|CrapeMyrtle|Rhododendron|PussyWillow|IrishYew'],1):
    for i,n in enumerate(names.split('|')): PAL[n]=(p,i)
def get(n):
    p,i=PAL[n]
    return [f"oa {p}","w 14",f"c {122+116*(i%5)} {70+35*(i//5)}","w 7"]
CEN=(366,124)
def put(n,x=None,y=None):
    s=get(n)
    if x is not None: s+=[f"d 366 124 {x} {y}","w 4"]
    return s
def unsel(): return ["c 120 192","w 3"]
