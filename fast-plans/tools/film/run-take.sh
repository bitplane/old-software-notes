#!/bin/bash
bash ~/work/fast-plans/t/reset.sh $1 && timeout 2400 python3 -I ~/work/fast-plans/t/take.py ~/work/fast-plans/take/$1
echo "EXIT $?"
