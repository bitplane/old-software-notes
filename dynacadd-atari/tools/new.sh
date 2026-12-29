# new.sh NAME : new part NAME with sheet SHEET, then A4, cm, scale 1cm:1cm (set after the sheet: a new sheet reloads the defaults)
bash "$(dirname "$(readlink -f "$0")")/d.sh" home m:400,250 w:0.5 k:Alt_L+n w:2 c:175,128 w:2 t:$1 k:Return w:5 c:430,272 w:1 c:175,160 w:3 c:175,160 w:3 t:sheet k:Return w:5 c:223,240 w:1 c:320,192 w:1 c:502,307 w:1 c:502,339 w:1 s:new_$1 c:175,352 w:3
