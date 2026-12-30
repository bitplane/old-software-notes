#!/usr/bin/env python3
"""voice.py SCRIPT OUTDIR: one wav per line of the script. The Spanish and German words are given to the voice as sounds."""
import re, subprocess, sys, os
SAY = {'Abajo': 'ɐbˈɑːhoʊ', 'Reflejo': 'ɹɛflˈɛhoʊ', 'Girarlo': 'hiːɹˈɑːɹloʊ', 'Copiarlo': 'koʊpjˈɑːɹloʊ', 'ausführen': 'ˈaʊsfyːɹən', 'Medidas': 'mɛdˈiːdɑːs',
       'Rayado': 'ɹaɪjˈɑːdoʊ', 'grabar como': 'ɡɹɑːbˈɑːɹ kˈoʊmoʊ', 'Lapiz': 'lˈɑːpiːs', 'Nuevo': 'nwˈeɪvoʊ', 'Distanc': 'dˈɪstɑːnk', 'Ficha': 'fˈiːtʃɑː',
       'Concentricas': 'koʊnsˈɛntɹiːkɑːs', 'Linea': 'lˈiːneɪɑː'}
for line in open(sys.argv[1]):
    if '|' not in line: continue
    i, text = [s.strip() for s in line.split('|', 1)]
    said = re.sub('(' + '|'.join(SAY) + r')([.,]?)', lambda m: '[[ ' + SAY[m[1]] + m[2] + ' ]] ', text)
    base = os.path.join(sys.argv[2], i)
    if os.path.exists(base + '.wav') and os.path.exists(base + '.txt') and open(base + '.txt').read() == said: continue
    r = subprocess.run(['~/oldcad-data/shared/voice/speak', base + '.wav', said], capture_output=True, text=True, stdin=subprocess.DEVNULL)
    print(i, r.stdout.strip() or r.stderr[-300:], flush=True); open(base + '.txt', 'w').write(said)
