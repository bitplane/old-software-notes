from lib import *
CX=(160,193,226,259,291); CY=(58,94,130,165,201,237,274,309)
clear()
for r in range(8):
    for c in range(5):
        do('c:299,9,3 w:1.8'); fields(40+45*c,20+22*r,70+45*c,35+22*r); do('k:Return w:1.5')
        do(f'c:364,391,3 w:1.3 c:{CX[c]},{CY[r]} w:.4 c:170,345 w:1')
do('c:629,27 w:4 s:patall')
saveas('PATALL2')
