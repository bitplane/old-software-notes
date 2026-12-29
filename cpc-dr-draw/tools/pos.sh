# pointer helpers (sourced by step.sh): positions are screenshot pixels; one key press moves about 20 px across, 19 px down
grab() { import -window "$(cpc_win)" -depth 8 gray:$1; }
where() { local d=Right e=Left; [ ${1:-0} -gt 384 ] && { d=Left; e=Right; }
  grab A.gray; key_ $d; grab B.gray; key_ $e; python3 -I $W/scripts/where.py A.gray B.gray $d; }
at() { local i cx cy nx ny; for i in 1 2 3 4; do read cx cy <<<"$(where $1)"; [ $cx = 0 ] && { sleep 6; [ $i = 4 ] && echo "at: pointer not found"; continue; }
    nx=$(( ($1-cx + ($1>cx?9:-9))/20 )); ny=$(( ($2-cy + ($2>cy?9:-9))/19 )); [ $nx = 0 -a $ny = 0 ] && return; mv_ $nx $ny; done; }
sel() { tap space; sleep ${1:-3}; }
m1() { at $((104+91*$1)) 95; sel ${2:-6}; }      # item 0..6 of the top menu row
m2() { at $((104+91*$1)) 116; sel ${2:-6}; }     # item 0..6 of the second menu row
dn() { tap Return; sleep ${1:-8}; }
