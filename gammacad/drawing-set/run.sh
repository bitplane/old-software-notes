#!/bin/bash
# run.sh PARTS.js [...] - in the box: send each "//// name" part of the file to the running serve.js, then take a picture.
cd ~/work/gammacad; export DISPLAY=:520; for p in $(scripts/mine 2>/dev/null); do kill -CONT $p; done
for f in "$@"; do rm -f gen/part-*.js; awk '/^\/\/\/\/ /{n=$2; f="gen/part-" n ".js"; printf "" > f; print n; next} {if(f)print > f}' "$f" > gen/names
  while read n; do r=$(scripts/do < gen/part-$n.js | grep -v '^done$' | tr '\n' ' '); echo "$n: $r" | cut -c1-200; case $n in _*) ;; *) sleep .4; scripts/shot $n;; esac; done < gen/names
done
for p in $(scripts/mine 2>/dev/null); do kill -STOP $p; done
