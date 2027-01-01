#!/bin/bash
# pr.sh OUTNAME SEP - in the open Print dialog: tick "to file" if needed, choose the separator (0 none 1 tab 2 arrow 3 comma 4 semicolon), print into OUTNAME
. ~/work/cadre/s/env.sh; cd $W
dark=$(import -window root -crop 8x8+358+408 +repage miff:- | convert miff:- -colorspace gray -threshold 50% -format '%[fx:int((1-mean)*64)]' info:)
[ "$dark" -ge 8 ] || m 361,411 w:.4
y=(502 515 529 542 555); m 531,480 w:.5 420,${y[$2]} w:.5 266,416 w:1 settle t:$1 w:.3 596,499 w:1 settle
