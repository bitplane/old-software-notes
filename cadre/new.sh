#!/bin/bash
# new.sh NAME [STOP] - fresh start, File New, type m/NAME.json
. ~/work/cadre/s/env.sh; cd $W; fresh.sh; m k:ctrl+n w:.5 settle k:Return w:.8 settle; READY=1 typein.py m/$1.json $2
