# WORKSHOP = the folder of the workshop that has tools/sandbox and tools/pause
export DISPLAY=:548; cd ~/work/printcadd-3d; P=$WORKSHOP/tools/pause
$P -r oc-data-printcadd-3d >/dev/null; python3 -B -I scripts/run.py "$@"; r=$?; $P oc-data-printcadd-3d >/dev/null; exit $r
