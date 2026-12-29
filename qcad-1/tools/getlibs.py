import gzip, re, sys, urllib.request, os, hashlib
base='http://archive.debian.org/debian/'
out=sys.argv[1]
raw=gzip.decompress(urllib.request.urlopen(base+'dists/woody/main/binary-i386/Packages.gz').read()).decode('latin-1')
pk={}; prov={}
for block in raw.split('\n\n'):
    d={}
    for line in block.split('\n'):
        if line and line[0] not in ' \t' and ':' in line:
            k,v=line.split(':',1); d[k]=v.strip()
    if 'Package' in d:
        pk[d['Package']]=d
        for p in d.get('Provides','').split(','):
            if p.strip(): prov.setdefault(p.strip(),d['Package'])
want=['libc6','libqt2','libstdc++2.10-glibc2.2','xlibs','zlib1g','libjpeg62','libpng2','libmng1','libfreetype6','liblcms1','libexpat1','libfontconfig1']
skip={'debconf','dpkg','perl','perl-base','cpp','xfree86-common','debianutils','fileutils','sed','textutils','xbase-clients','libdb2','ucf','libpaper1','cdebconf','libdps1'}
done=set(); q=list(want)
while q:
    n=q.pop(0)
    if n in done or n in skip: continue
    done.add(n)
    if n not in pk: n=prov.get(n,n)
    if n not in pk: print('not found',n); continue
    d=pk[n]
    for dep in (d.get('Depends','')+','+d.get('Pre-Depends','')).split(','):
        dep=dep.split('|')[0].split('(')[0].strip()
        if dep: q.append(dep)
    f=os.path.join(out,os.path.basename(d['Filename']))
    data=urllib.request.urlopen(base+d['Filename']).read()
    assert hashlib.md5(data).hexdigest()==d['MD5sum'],f
    open(f,'wb').write(data); print(os.path.basename(f),len(data))
