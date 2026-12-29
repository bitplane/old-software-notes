# helper functions, run inside the box: . $SHOP/programs/varicad-1999-demo/new/notes/tools/drive-lib.sh ; then: begin TAG NEWNAME
# S NAME = screenshot, Q LABEL = copy of the prompt lines, SH OUT SHOT... = one sheet of both (in $E).
export J=$HOME/tmp/oc-learn-varicad-1999-demo D=179 DISPLAY=:179
E=$J/e2; mkdir -p $E
md() { xdotool mousemove $1 $2; sleep 0.25; xdotool mousedown ${3:-1}; sleep 0.15; xdotool mouseup ${3:-1}; sleep 0.6; }
sx() { rx $1; }
sy() { ry $1; }
C() { md $(sx $1) $(sy $2) 1; }          # left click at mm x y
M() { xdotool mousemove $(sx $1) $(sy $2); sleep 0.6; }
R() { if [ $# = 2 ]; then md $(sx $1) $(sy $2) 3; else md 440 350 3; fi; }   # right = confirm
B() { md 440 350 2; }                    # middle = back
K() { xdotool key --delay 200 "$@"; sleep 0.5; }
T() { xdotool type --delay 90 -- "$1"; sleep 0.4; }
Y() { T "$1"; K Return; sleep 0.8; }     # command
P() { K k; T "$1,$2"; K Return; sleep 0.4; }   # typed point
ESC() { K Escape; }
S() { import -window root $E/$1.png; }   # shot
QN=0; SESS=x
# prompt strip: Q label  -> crop of the prompt lines, labelled
# drawing area snapshot
D2() { import -window root -crop 1000x680+0+0 +repage $E/$1.png; }
QS() { (cd $E; convert q_${SESS}_*.png -append qs_$SESS.png); }
N() { Y vyv; T "$1"; K Return; sleep 1; K Return; sleep 1.5; }
PK() { K k; T "$1,$2"; K Return; sleep 0.4; }   # enter absolute mode, first point
PT() { T "$1,$2"; K Return; sleep 0.4; }        # further points while in absolute mode
EN() { K Return; sleep 0.6; }
RESIZE() { W=$(xdotool search --name VariCAD | head -1); xdotool windowsize $W 1003 700; sleep 1; xdotool windowsize $W 1012 760; sleep 1; xdotool windowmove $W 0 0; sleep 1; }
LN() { Y car; PK $1 $2; PT $3 $4; R; ESC; }     # one line, typed
L2() { Y car; C $1 $2; C $3 $4; R; ESC; }
rx() { python3 -c "print(round(2+2.053*$1))"; }; ry() { python3 -c "print(round(671-2.053*$1))"; }
PI() { xdotool mousemove $(($(rx $1)+6)) $(($(ry $2)+6)); sleep 0.3; md $(rx $1) $(ry $2) 1; }   # pick an item (aperture 14)
# compact strip + shots on one sheet:  SHEET name shot...
Q() { QN=$((QN+1)); f=$E/q_${SESS}_$(printf %02d $QN).png; import -window root -crop 560x60+0+678 +repage $f; convert $f -background white -fill black -pointsize 15 -splice 100x0 -gravity west -annotate +3+0 "$QN $1" $f; }
SH() { out=$1; shift; (cd $E; n=$(ls q_${SESS}_*.png | wc -l); montage q_${SESS}_*.png -tile 1x -geometry +0+2 _q.png; for s in "$@"; do convert $s.png -crop 884x642+0+36 +repage -resize 560x -bordercolor red -border 2 _s_$s.png; done; a=(); for s in "$@"; do a+=(_s_$s.png); done; convert "${a[@]}" -append _r.png; convert _q.png _r.png +append $out.png); }
begin() { SESS=$1; rm -f $E/q_${1}_*.png; ESC; ESC; N $2; APE; }
DLG() { xdotool mousemove 450 350; sleep 0.3; Y "$1"; sleep 0.6; }
RC() { Y obd; C $1 $2; C $3 $4; R; ESC; ESC; }
PC() { PI $1 $2; }
WS() { md $(rx $1) $(ry $2) 1; md $(rx $3) $(ry $4) 1; sleep 0.3; }   # select by window (click two corners in empty space)
APE() { DLG ape; md 465 275; md 401 501; sleep 0.8; ESC; }
