#!/bin/bash
# ssh.sh "COMMAND" - run on the emulator machine, in the work folder, without the port-forwarding noise
ssh ${EMU_HOST:-EMU_HOST} "cd ~/tmp/varkon-learn; $1" 2> >(grep -v -E '8756' >&2)
