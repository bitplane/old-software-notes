"""gen.py: cues of the Zicon film -> steps.txt.  python3 gen.py [lengths.json] > steps.txt"""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
IC = dict(tipA=32, tipB=64, turnR=96, turnL=128, spinA=160, spinB=192, near=224, far=256, up=288, down=318, right=350, left=382, disc=424, centre=456, mag=488, lasso=520, one=552, two=584, bin=616)
HD = dict(disk=70, util=380, status=484, output=580)
def icon(n, w=1.0): return [f'P {IC[n]} 24', 'W .15', 'B x', f'W {w}']
def again(w=1.0): return ['B x', f'W {w}']
def menu(h, row, w=.8, look=.5): return [f'P {HD[h]} 372', 'W .15', 'B x', f'W {look}', f'P {HD[h]} {(23-row)*16}', 'W .5', 'FLUSH', 'B x 10', f'W {w}']
def ans(t, w=.8): return ['FLUSH', 'W .6', f'T {t}', 'W .5', 'K Return', f'W {w}']
def at(x, y): return [f'P {320+x} {200+y}', 'W .2']
def go(x, y, b='x', w=.35):
    if b == 'x': return at(x, y) + ['X', f'W {w}']
    return at(x, y) + ['U', 'B m 11', 'U', f'W {w}']
def pick(x, y, w=.9): return at(x+5, y-5) + ['B m 5', f'W {w}']
def clear(): return icon('bin', 1.2) + ['FLUSH', 'B m', 'W 1.5', 'IDLE']
BARN = [(-90,-100),(-90,-20),(-62,22),(0,50),(62,22),(90,-20),(90,-100)]
