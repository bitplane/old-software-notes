# check.py : the title bar of each picture taken after reopening must equal the one taken when it was saved
import os,subprocess
W=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def title(p): return subprocess.run(['convert',p,'-crop','470x11+138+32','+repage','rgb:-'],capture_output=True,check=True).stdout
bad=[];n=0
for f in sorted(os.listdir(W+'/out/disk')):
    if not f.endswith('#C5C000'): continue
    nm=f.split('#')[0]; a=f'{W}/shots/{nm}.png'; b=f'{W}/shots/re_{nm}.png'
    if not os.path.exists(b) or title(a)!=title(b): bad.append(nm); continue
    n+=1
    subprocess.run(['cp',f'{W}/out/disk/{f}',f'{W}/fine/{f}'],check=True)
    subprocess.run(['convert',b,'-crop','640x206+32+16','+repage','+dither','-colors','32','-strip',f'{W}/fine/pictures/{nm}.png'],check=True)
print('reopened ok',n,'bad',bad)
