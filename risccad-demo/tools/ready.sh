# ready.sh - restart RISC OS, blank drawing, Snap right, help bar bottom, grid snap
cd $HOME/tmp/oc-learn-risccad-demo
bash tools/fresh.sh >/dev/null 2>&1
exec timeout 60 python3 tools/a.py g:695,523,695,200 w:1 c:897,757 w:4 g:44,150,975,150 w:1 c:700,400 w:1 g:7,60,7,710 w:1 c:700,400 w:1
