#!/bin/bash
# x.sh CMD...  commands to the running emulator, pictures into run/shots
cd ~/work/dynacadd-atari; timeout ${TMO:-110} python3 -I tools/emu.py run/${AVI:-probe.avi} - "$@"
