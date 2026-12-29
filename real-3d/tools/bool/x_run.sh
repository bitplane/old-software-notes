# host script, from the workshop folder: x_run.sh TAG Y FIRSTROW SECONDROW ...  one fresh program each
W=$(cd "$(dirname "$0")" && pwd)
while [ $# -ge 5 ]; do
  [ -f $W/fsuae.pid ] && { tools/box timeout 30 bash $W/stop.sh; rm -f $W/fsuae.pid $W/xvfb.pid; sleep 3; }
  tools/box timeout 60 bash $W/start.sh 159 >>$W/x_run.log 2>&1 || { echo "start failed $1"; exit 1; }
  tools/box timeout 200 bash $W/x_setup.sh >>$W/x_run.log 2>&1 || echo "setup $1 rc $?"
  tools/box timeout 300 bash $W/x_op.sh $1 $2 $3 $4 $5 >>$W/x_run.log 2>&1 || echo "op $1 rc $?"
  echo done $1; shift 5
done
