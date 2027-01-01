export GFA_WORK=~/work/gfa-draft-20-fr GFA_DISPLAY=467 SPEED=1.3
export EXTRA="--printer $GFA_WORK/st/printer.prn --rs232-out $GFA_WORK/st/plot.rs232"
cd $GFA_WORK
D="python3 -B tools/drive.py"
PID(){ cat st/hatari.pid 2>/dev/null; }
go(){ p=$(PID); [ -n "$p" ] && kill -CONT $p 2>/dev/null; }
pause(){ sleep 1; p=$(PID); [ -n "$p" ] && kill -STOP $p 2>/dev/null; }
quit_(){ go; bash tools/stop.sh; sleep 1; }
shot(){ DISPLAY=:467 import -window root -crop 640x400+0+0 +repage shots/$1.png; }
# wait until the screen stops changing
settle(){ local a= b; for i in $(seq 1 ${1:-40}); do sleep 0.7; b=$(DISPLAY=:467 import -window root -crop 640x400+0+0 +repage rgba:- | md5sum); [ "$a" = "$b" ] && return 0; a=$b; done; }
boot(){ quit_; BOOT=8 bash tools/start.sh mono 'C:\GFADRAFT.PRG'; sleep ${SELW:-12}; $D home t:$1 k:Return w:4 C:100,45 w:1 r w:1; }
new_(){ $D home r u:462,108 w:1.5 c:277,233 w:2; }
sv(){ $D home r u:103,28 w:1.5 k:Escape t:$1 k:Return w:2.5; [ -f c/$1 ] && echo saved $1 || echo NOT $1; }
sh_(){ out=$1; shift; montage -label %t -tile ${T:-3x} -geometry ${G:-+2+2} $(for n in "$@"; do echo shots/$n.png; done) shots/$out.png; }
u(){ $D home u:$1 w:${2:-2}; }
L(){ local a=(); for p in "$@"; do a+=(C:$p w:0.5); done; $D home "${a[@]}" r w:0.5; }
px(){ python3 -c "print(f'{round($1*4)+1},{round(376-($2)*4)}')"; }
ty(){ local y=(0 162 194 226 258); u 176,28 2; $D c:321,${y[$1]} w:1.5; }
wid(){ u 176,44 2; $D k:Escape t:$1 k:Return w:1.5; }
std(){ ty 1; wid 0.3; }
# circle cx cy r (mm); ellipse cx cy a b
oval(){ local m=$1 a=$(px $2 $3) b=$(px $(python3 -c "print($2+2*$4)") $(python3 -c "print($3-2*$5)")); u 396,$m 2; $D g:$a,$b w:1 c:$b w:1.5 r w:1; }
circ(){ oval 28 $1 $2 $3 $3; }
elli(){ oval 44 $1 $2 $3 $4; }
new0(){ std; new_; }
read_(){ python3 -B -I tools/read_gfa20.py c/$1; }

# segment of a circle: cx cy r, start x y, end x y (clockwise)
seg(){ local a=$(px $1 $2) b=$(px $(python3 -c "print($1+2*$3)") $(python3 -c "print($2-2*$3)")); u 396,92 2; $D g:$a,$b w:1 c:$b w:2 g:$(px $4 $5),$(px $6 $7) w:1 c:$(px $6 $7) w:1.5 r w:1; }
arc3(){ u 396,124 2; $D C:$1 w:1 C:$2 w:1 C:$3 w:1 r w:1; }
done_(){ sv $1; shot $2_$1; }
rectl(){ L $1,$2 $3,$2 $3,$4 $1,$4 $1,$2; }
# hat angle spacing : first box typed, second box cancelled
fld(){ $D k:Escape t:$1 k:Down k:Escape t:$2; }
hat1(){ u 396,204 2.5; fld $1 $2; $D k:Return w:2.5; shot h_b2; }
Q(){ $D M:$1 w:1 down w:0.3 up w:2; }
corner(){ L 10,30 40,30 40,60; }
rnd(){ u 396,140 2.5; $D k:Escape t:$1 k:Return w:2; Q 25,30; Q 40,45; $D r w:1.5; }
# dim limiter(1 arrow,2 stroke,3 none) decimals(0-3) line1 line2 figure
dim(){ local lx=(0 232 321 409) dy=(161 193 225 257); u 396,236 2.5; $D c:${lx[$1]},229 w:2.5 c:320,${dy[$2]} w:2.5; Q $3; Q $4; Q $5; $D r w:1.5; }
sc(){ u 462,268 2.5; $D k:Escape t:$1 k:Return w:1.5; }
inch(){ u 462,284 2; }
drect(){ new_; rectl 30 30 70 55; dim $1 $2 30,40 70,48 50,52; }
d2(){ u 511,28 2; u 316,$1 2.5; }
back(){ u 487,28 2; }
trot(){ local y=(158 190 222 254); d2 236; $D c:320,${y[$1]} w:1.5; back; }
tzoom(){ d2 268; case $1 in 14) $D c:225,206;; 13) $D c:225,238;; 12) $D c:225,270;; 1) $D c:305,238;; 2) $D c:385,206;; 3) $D c:385,238;; 4) $D c:385,270;; esac; $D w:1.5; back; }
txt(){ $D home M:$1 w:0.8 "t:$2" w:1.5 r w:1; }
wbase(){ L 30,30 50,30 50,45; txt 34,36 F; }
win(){ $D home g:101,176,221,276 w:1.5; }
fix(){ $D w:1.5 c:${1:-160,226} w:1.5 r w:1.5; }
wop(){ new_; wbase; win; u 244,$1 2.5; shot w_$2; fix $3; }
ssave(){ u 319,28 2.5; $D k:Escape t:$1 k:Return w:3; }
sload(){ u 319,44 2.5; $D k:Escape t:$1 k:Return w:4; }
place(){ $D g:61,336,${1:-221},${2:-216} w:1.5 c:${1:-221},${2:-216} w:1.5 r w:1.5; }
imove(){ u 462,92 2.5; fld $1 $2; $D k:Return w:2.5; }
