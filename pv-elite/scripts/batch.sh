#!/bin/bash
# batch.sh JOB.py - fresh PC, then the job. The PC is left frozen.
cd ~/work/pv-elite; ./stop.sh; ./boot.sh >/dev/null; ./run.sh "$1"; read X U < pids; kill -STOP $U
