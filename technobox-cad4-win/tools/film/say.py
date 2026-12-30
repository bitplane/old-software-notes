import sys, subprocess, concurrent.futures as cf
respell = {'Datei': 'Dah tie'}
todo = dict(l.rstrip('\n').split('\t') for l in open(sys.argv[1]))
def one(n):
    t = todo[n]
    for a, b in respell.items():
        t = t.replace(a, b)
    subprocess.run(['timeout', '150', '~/oldcad-data/shared/voice/speak', f'{sys.argv[2]}/{n}.wav', t], check=True, capture_output=True)
with cf.ThreadPoolExecutor(4) as ex:
    list(ex.map(one, sys.argv[3:] or todo))
