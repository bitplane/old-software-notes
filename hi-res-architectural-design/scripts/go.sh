# usage (inside the box): go.sh DISK1.do [DISK2.do] : start the IIe, boot to the design menu, pause
W=$HOME/work/hires-arch
bash $W/scripts/quit.sh
bash $W/scripts/start2e.sh "$@"
sleep 2
python3 -I - $(cat $W/cfg/mame.pid) > $W/cfg/real.pid <<'P'
import os,sys
top=int(sys.argv[1]); par={}; nm={}
for d in os.listdir('/proc'):
    if d.isdigit():
        try: s=open('/proc/%s/stat'%d).read()
        except OSError: continue
        nm[int(d)]=s[s.index('(')+1:s.rindex(')')]; par[int(d)]=int(s[s.rindex(')')+2:].split()[1])
for p in nm:
    q=p
    while q in par and q!=top: q=par[q]
    if q==top and nm[p]=='mame': print(p)
P
printf 'fast\nw 3\nslow\nw 2\nk Return\nw 1\nt 1\nk Return\nfast\nw 3\nslow\nw 2\ns boot\n' > $W/run/boot.txt
bash $W/scripts/run.sh $W/run/boot.txt
