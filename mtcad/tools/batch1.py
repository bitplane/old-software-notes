import sys,os; sys.path.insert(0,os.path.expanduser("~/tmp/mtcad-learn/tools")); from mt import *
os.makedirs(DD+'/re',exist_ok=True)
def one(n,pl=0):
    openf(n+'.dra'); shot('re-'+n); dxfout(n)
    sub(1,1,160,6); dlg('保存'); sel(f'c:\\d\\re\\{n}.dra'); key('Return'); nap(.6); print(n,'copy',fresh_file('re/'+n+'.dra'),wins())
    if pl:
        w=plot((0,0),(29700,21000)); print(w); key('Return'); nap(1.2); snap(1); esc()
for a in sys.argv[1:]: one(a.strip('+'),a.endswith('+'))
print('ALL DONE')
