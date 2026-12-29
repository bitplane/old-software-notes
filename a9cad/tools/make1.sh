cd ~/work/a9cad
# mk NAME X Y inputs...
mk() { n=$1; shift; bash scripts/new.sh; bash scripts/t.sh $n "$@"; bash scripts/x.sh "k Escape"; bash scripts/save.sh $n; bash scripts/close.sh; }
mk line 13 122 "0,0" "4,3"
mk rectangle 13 143 "0,0" "4,3"
mk circle 13 185 "2,2" "1"
mk arc-0-90 M 119 "2,2" "1.5" "0" "90"
mk arc-30-200 M 119 "2,2" "1.5" "30" "200"
mk ellipse 13 207 "2,2" "4,2" "1"
mk ellipse-tilted 13 207 "2,2" "4,4" "1"
mk polyline 13 228 "0,0" "2,3" "4,0" RC
mk polyline-c 13 228 "0,0" "2,3" "4,0" "c" RC
mk text 13 249 "0,0" "0" "TEST TEXT"
mk text-45deg 13 249 "0,0" "45" "TEST TEXT"
mk dim-aligned 13 297 "0,0" "4,3" "1,3"
mk dim-vertical 13 318 "0,0" "4,3" "6,1"
mk dim-horizontal 13 339 "0,0" "4,3" "2,5"
mk dim-angular 13 360 "0,0" "4,0" "4,3" "3,1"
cd shots; montage -label %f d_{line,rectangle,circle,arc-0-90,arc-30-200,ellipse,ellipse-tilted,polyline,polyline-c,text,text-45deg,dim-aligned,dim-vertical,dim-horizontal,dim-angular}.png -crop 740x570+52+80 +repage -geometry 370x285+3+3 -tile 4x sh.png
