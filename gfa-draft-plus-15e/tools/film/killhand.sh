#!/bin/bash
for p in $(pgrep -f "python3 $1/tools/$2"); do kill $p; done
