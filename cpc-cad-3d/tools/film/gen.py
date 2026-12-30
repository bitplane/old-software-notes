#!/usr/bin/env python3
"""gen.py TAKE VOICEDIR: write TAKE/steps.txt from film.py and the lengths of the lines"""
import sys,os,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import film; from mk import conv
L=json.load(open(sys.argv[2]+'/lens.json')); out=[]
for i,c in enumerate(film.CUES):
    out.append('M %d'%i)
    if "cut" in c: out+=conv(c['cut'])
    else: out+=conv(c['keys'])+['A %.2f'%L[c['words']][1],'W %g'%c['gap'],'S c%02d'%i]
os.makedirs(sys.argv[1],exist_ok=True); open(sys.argv[1]+'/steps.txt','w').write('\n'.join(out)+'\n')
