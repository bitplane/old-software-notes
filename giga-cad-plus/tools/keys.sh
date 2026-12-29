# run inside tools/box once per X server: unshifted keycodes for + @ * so that VICE sends them without Shift
export DISPLAY=:${D:-132}
xmodmap -e 'keycode 21 = equal equal' -e 'keycode 191 = plus plus' -e 'keycode 192 = at at' -e 'keycode 193 = asterisk asterisk' -e 'keycode 194 = colon colon'
