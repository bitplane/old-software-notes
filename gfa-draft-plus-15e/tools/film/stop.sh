#!/bin/bash
# stops this job's Hatari only (by its pid)
W=$1; p=$(cat $W/hatari.pid); kill $p 2>/dev/null; sleep 2; kill -0 $p 2>/dev/null && kill -9 $p; echo stopped
