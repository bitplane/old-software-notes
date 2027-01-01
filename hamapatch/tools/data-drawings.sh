# The testdata/fine drawings, one line each: from BASE NAME step... (helpers: data-lib.sh, set W to your work folder).
# Restart the program (up) between batches: after ticking boxes the Patch edit buttons can stay greyed.
cd $W/scripts; . ./data-lib.sh; up
cd ~/work/hamapatch/scripts; . ./lib.sh
from base-square move-xyz sa trans 1.25 -2.5 3.75
from base-square scale-uneven sa scl 3 0.5 1
from base-square rotate-z30 sa rot 0 0 30
from base-square rotate-x60 sa rot 60 0 0
from base-square hidden tick 445
from base-square export-off tick 469
from base-square no-shadow tick 494
from base-square disable-edit tick 518
from base-square move-large sa trans 100000 -50000 20000
openf move-large; selall; bounds move-large
from base-square move-small sa trans 0.001 0.002 -0.003
openf move-small; selall; bounds move-small
from move-xyz flip-x sa model 85
from move-xyz flip-y sa model 102
from move-xyz flip-z sa model 119
from base-square shift-min sa shiftmin
from base-square name-long rename "ABCDEFGHIJ klmnopqrst 0123456789 _-end"
from base-square colour-123456 colour 18 52 86
from base-square camera-typed camset 3 4 -12 1 2 0.5 55
from base-square surface-on showB 158
from base-square point-typed cpoint 1.5 -2.25 3
from base-square name-long rename "ABCDEFGHIJ klmnopqrst 0123456789 _-end"
from base-square name-accents rename "Café Übung"
new1 108; saveas base-circle; x "s m_base-circle"
from base-circle circle-peak sa tool 463
from base-square square-round sa tool 485
openf base-square; tool 157; x "c 206 556" "w 0.7" "s sc"; model 316; x "s sub1"; saveas edge-subdivided; x "s m_edge-subdivided"
openf base-square; tool 111; dr 215 545 240 568; tool 389; saveas point-deleted; x "s m_point-deleted"
openf base-circle; selall; tool 261; dr 206 577 206 500; x "s weit"; saveas circle-weight; x "s m_circle-weight"
openf base-circle; tool 111; dr 190 540 225 560; tool 515; x "s cp0"; dr 206 551 260 530; x "s cp1"; saveas circle-cp; x "s m_circle-cp"
from base-square name-long rename "ABCDEFGHIJ klmnopqrst 0123456789 _-end"
from base-square name-accents rename "Café Übung"
pk(){ box1 170 540 215 590; tool 463; }
from base-circle circle-peak pk
rd(){ selall; tool 485; }
from base-square square-round rd
sd(){ tool 157; x "c 206 556" "w 0.7"; model 316; }
from base-square edge-subdivided sd
dp(){ box1 215 545 240 568; tool 389; }
from base-square point-deleted dp
hp(){ box1 215 545 240 568; x "k Escape" "c 83 37" "w 0.7" "c 120 197" "w 1"; }
from base-square point-hidden hp
new1 74; saveas base-cylinder; x "s m_base-cylinder"
dc(){ tool 157; x "c 206 556" "w 0.7" "s dc0"; model 333; }
from base-cylinder curve-deleted dc
cp(){ box1 175 565 197 590; tool 515; dr 185 577 150 530; x "s cp2"; }
from circle-peak circle-cp cp
sd(){ tool 157; x "c 206 556" "w 0.7"; model 316; x "c 621 381" "w 1.5"; }
from base-square edge-subdivided sd
tw(){ obj; x "c 848 319" "w 1"; ins 108; }
from base-square two-objects tw
oc(){ obj; x "c 897 319" "w 1.5"; }
from base-square object-copied oc
oe(){ obj; x "c 848 319" "w 1.5"; }
from base-square object-new-empty oe
od(){ obj; x "c 945 319" "w 1.5" "s od" "k Return" "w 1"; }
from two-objects object-deleted od
bl(){ etc 883 470; x "s bl" "k Return" "w 1"; }
from two-objects objects-blended bl
so(){ etc 880 341; }
from two-objects show-only-selected so
eo(){ etc 880 427; }
from two-objects export-only-selected eo
ed(){ etc 893 384; }
from two-objects edit-only-selected ed
ln(){ x "c 905 110" "w 0.7" "c 848 319" "w 1.5"; }
from base-square light-point ln
lm(){ lig; typ 868 453 -1.5; typ 921 453 2; typ 980 453 -3; x "k Return" "w 1"; }
from light-point light-moved lm
lt(){ lig; x "c 866 $1" "w 1.2"; }
from light-point light-spot lt 537
from light-point light-cylinder lt 558
from light-point light-area lt 579
from light-point light-shadowless lt 639
lc(){ lig; colour 10 200 30; }
from light-point light-colour lc
l2(){ lig; x "c 848 319" "w 1.5"; }
from light-point light-two l2
mn(){ x "c 961 110" "w 0.7" "c 848 319" "w 1.2"; }
from base-square mat-new mn
ms(){ tree3; x "c 935 185" "w 1"; typ 894 383 10; typ 894 420 200; typ 894 453 30; typ 894 490 128; typ 894 523 64; x "k Return" "w 1"; }
from mat-new mat-colour ms
mp(){ tree3; x "c 915 169" "w 1" "c 886 $1" "w 1.2"; }
from mat-new mat-checker mp 403
from mat-new mat-hexagon mp 428
from mat-new mat-brick mp 453
from mat-new mat-colormap mp 478
mf(){ tree3; x "c 895 153" "w 1" "c 880 511" "w 1.2"; }
from mat-new mat-finish mf
from base-circle array-rotate arr 5 30 0
from base-circle array-many arr 50 0 0.1
as(){ assign mat; }
from mat-colour mat-assigned as
ev(){ x "c 905 110" "w 0.7" "c 848 319" "w 1.2" "c 961 110" "w 0.7" "c 848 319" "w 1.2"; obj; x "c 915 138" "w 0.7"; assign ev; }
from two-objects everything ev
new1 74; saveas cylinder-tmp
from base-cylinder cylinder-moved sa trans 1.25 -2.5 3.75
openf base-cylinder
ex 177 base-cylinder.mdl m; ex 194 base-cylinder.x a; ex 211 base-cylinder.dxf b; ex 228 base-cylinder.py n; ex 279 base-cylinder-megapov.pov n; ex 296 base-cylinder.mqo b
ex 313 base-cylinder.pov n; ex 330 base-cylinder.pyg a; ex 347 base-cylinder.rib n; ex 364 base-cylinder.spt n; ex 397 base-cylinder.wrl b; ex 415 base-cylinder.obj a
openf cylinder-moved; ex 415 cylinder-moved.obj a; ex 211 cylinder-moved.dxf b; ex 364 cylinder-moved.spt n
newdoc; x "k n" "w 1"; model 299; x "c 472 384" "w 2" "s font"; x "k Return" "w 1.5" "c 500 394" "k End" "k shift+Home" "t Hama 12" "w 0.7" "s txt" "k Return" "w 2"; saveas text-hama; x "s m_text-hama"
# text-hama: newdoc; x "k n"; model 299; x "c 392 358" "w 2" "k Return" "w 1.5" "c 550 396" "k End" "k shift+Home" "t Hama 12" "k Return"; saveas text-hama
