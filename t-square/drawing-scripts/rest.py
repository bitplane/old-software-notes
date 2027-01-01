done=[l.split('\t')[0] for l in open(D+'/run/reopen.log') if '\tok\t' in l]
exec(open(D+'/run/dump.py').read().replace("if __name__=='__main__':",'if 0:'),g:={})
t0=time.time()
for n in [n for n in g['index']() if n not in done]:
    if time.time()-t0>540: break
    reopen([n])
