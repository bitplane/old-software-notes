#!/bin/bash
# fresh.sh - kill our CADRE, start it again and accept the agreement
. ~/work/cadre/s/env.sh; cd $W; tree -KILL; sleep 1; start.sh; m k:Return w:.5 settle
