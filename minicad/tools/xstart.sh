#!/bin/bash
# inside the box: hidden display 175 with a window manager
cd $HOME/work/minicad
if [ ! -S /tmp/.X11-unix/X175 ]; then
  setsid Xvfb :175 -screen 0 1024x768x24 -nolisten tcp > xvfb.log 2>&1 &
  echo $! > xvfb.pid; sleep 3
  DISPLAY=:175 setsid openbox > openbox.log 2>&1 &
  echo $! > openbox.pid; sleep 2
fi
ls /tmp/.X11-unix/X175; cat xvfb.pid openbox.pid
