# fresh.sh - (re)start the Acorn (RISC OS 4.02) with RiscCAD on the icon bar and windows on $.Work and $.D. Left paused.
. "$(dirname "$0")/env.sh"; cd $W
timeout 30 bash tools/stop.sh >/dev/null 2>&1
{ for a in Library Templates Patterns; do echo "Filer_Boot HostFS::HostFS.\$.Work.!$a"; done; echo "Filer_Run HostFS::HostFS.\$.Work.!RiscCAD"; } > "rpc4/hostfs/DeskF,feb"
BOOT=${BOOT:-22} timeout 100 bash tools/run.sh
