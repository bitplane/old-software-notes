# Round 2 driving script (pr). A record of what was clicked, in order; later parts assume the screen left by earlier ones.
export DISP=${DISP:-2754}; source "$(dirname "$0")/drive.sh"
# --- pr1.sh
key alt+o f
key alt+f r; sleep 2.5; shot D1.png; key Escape; sleep 1
key alt+f p; sleep 2.5; shot D2.png; key Return; sleep 4; shot D3.png; typ 'C:\T\LEVELS.PS'; key Return; sleep 6; shot D4.png
