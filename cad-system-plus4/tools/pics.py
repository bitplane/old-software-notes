M=lambda k:"\\x11"*k+"\\x0d"
import os; a=['s:5','m:detach 8','m:attach "'+os.environ['HOME']+'/tmp/oc-try-cad-system-plus4/disk/open.d64" 8']
def view(v): a.extend([f'k:{M(1)}','s:1','k:'+''.join(f'{n}\\x0d' for n in v),'s:4','k:\\x20','s:2'])
def load(n): a.extend(['m:warp on',f'k:{M(5)}','s:2','k:1','s:1',f'k:{n}\\x0d','s:5','k:\\x20','s:2','m:warp off'])
def fl(): a.extend([f'k:{M(1)}','s:1','k:\\x20','s:2'])
def draw(n,t=6): a.extend(['m:warp on',f'k:{M(4)}',f's:{t}','m:warp off','s:1',f'p:{n}','k:\\x20','s:2'])
first=True
for n in ['points-only','numbers','line','triangle','square','square-open','square-noend','cube','cube-moved']:
    load(n); view((25,-30,20,5,5,4)) if first else fl(); first=False; draw(n)
load('house'); view((20,-18,10,4,3,3)); draw('house')
print('bash ~/work/cad-system-plus4/scripts/d.sh '+' '.join("'"+x+"'" for x in a))
