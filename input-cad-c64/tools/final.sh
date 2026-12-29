cd $HOME/work/input-cad-c64
# A: the guide's first drawing, in a freshly started program, as written
bash scripts/boot.sh
bash scripts/s.sh k:z w:3 k:Return w:3 k:F1 w:2 k:Home w:2 k:End w:2 q:Right*5 q:Down*5 w:2 s:q1 q:exclam w:1 q:Right*20 w:1 q:quotedbl w:1 q:Down*10 w:1 q:numbersign w:2 s:q2 \
 k:r w:2 k:1 w:1 k:Return w:2 k:3 w:1 k:Return w:2 s:q3 k:Return w:4 s:q4 k:Escape w:2 k:1 w:1 q:Down*15 w:1 k:Return w:1 q:Right*20 w:1 k:Return w:2 k:Return w:4 s:q5 \
 k:Escape w:2 k:Escape w:2 k:Escape w:2 s:q6 k:s w:3 k:n w:2 "t:plan 1   " w:1 k:Return w:2 s:q7 k:s w:10 s:q8 k:Escape w:3
cp out.png walk.png
# B: restart and reopen
export EXTRA="-virtualdev4 -device4 1 -pr4drv mps803 -pr4output graphics"
bash scripts/boot.sh
clr="k:l w:2 k:g w:2 k:j w:3 k:Escape w:3"
load(){ echo "k:s w:3 k:n w:2 $1 w:1 k:Return w:2 k:l w:9 k:Escape w:3 k:z w:3 k:Return w:5"; }
bk="k:Escape w:2 k:Escape w:3"
bash scripts/s.sh k:s w:3 k:n w:2 "t:plan 1   " w:1 k:Return w:2 k:l w:9 k:Escape w:3 k:z w:3 k:Return w:5 s:r0 $bk k:d w:4 s:r1 k:Return warp w:40 warp w:3 nowarp s:r2 k:Escape w:3
cp out.png reopen.png
bash scripts/s.sh $clr $(load t:testpic20) s:v20 $bk \
 $clr $(load t:testpic21) s:v21 k:Escape w:3 k:v w:3 q:Right*4 w:2 s:x1 k:Return w:6 s:x2 k:Return w:4 s:x3 $bk \
 $clr $(load t:testpic22) s:v22 $bk $clr $(load t:testpic23) s:v23 $bk \
 $clr $(load t:testpic24) s:v24 k:BackSpace w:3 k:1 w:2 k:Return w:3 s:x4 k:Return w:3 s:x5 k:Escape w:3 $bk \
 $clr $(load t:testpic25) s:v25 $bk $clr $(load t:testpic26) s:v26 $bk
cp out.png re1.png
bash scripts/s.sh $clr $(load t:testpic11) s:v11 $bk $clr $(load t:testpic12) s:v12 $bk \
 $clr $(load t:testpic10) s:v10 p:F4 w:4 s:x6 $bk \
 $clr $(load t:testpic20) $bk k:s w:3 k:a w:2 s:x7 k:s w:10 k:Escape w:3
cp out.png re2.png
bash scripts/drive.sh quit
ls -la prnt* *.bmp 2>/dev/null; ls -t | head -8; c1541 work.d64 -list | grep prg
