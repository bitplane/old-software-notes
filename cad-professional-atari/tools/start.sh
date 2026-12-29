#!/bin/bash
# tools/box bash start.sh [desk]   CAD project 1.3 demo in Hatari (mono ST, 4 MB, EmuTOS 1.3) on hidden display :149.
# Settings: CADP_WORK (work folder, default $HOME/tmp/oc-learn-cad-professional-atari), CADP_ZIP (GC_100.ZIP),
# SHOP (the workshop), ROM (another TOS image), MEM (megabytes). C: = $W/c. "desk" boots the desktop only.
SHOP=${SHOP:-~/oldcad-data}; W=${CADP_WORK:-$HOME/tmp/oc-learn-cad-professional-atari}
ZIP=${CADP_ZIP:-$SHOP/programs/cad-professional-atari/original/GC_100.ZIP}; here=$(dirname "$(readlink -f "$0")")
mkdir -p "$W/run/shots" "$W/unpack"
if [ ! -f "$W/c/PROJECT.PRG" ]; then
  ( cd "$W/unpack" && unzip -o -q "$ZIP" && mkdir -p "$W/c" && cp -r GC_100/. "$W/c/" )
  mv "$W/c/REPLAY.ACC" "$W/unpack/"      # the self-running demo's player: EmuTOS panics on it at boot
  mkdir -p "$W/c/AUTO" && cp "$here/FONTFIX.PRG" "$W/c/AUTO/"     # against the bus error at program start
fi
if ! DISPLAY=:149 xdpyinfo >/dev/null 2>&1; then
  setsid Xvfb :149 -screen 0 1280x800x24 -nolisten tcp >"$W/run/xvfb.log" 2>&1 &
  echo $! > "$W/run/xvfb.pid"; sleep 2
fi
auto=(--auto 'C:\PROJECT.PRG'); [ "$1" = desk ] && auto=()
setsid "$SHOP/tools/sandbox" --display 149 "$W" -- env SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=x11 /usr/bin/hatari --confirm-quit off \
  --tos "${ROM:-$SHOP/shared/emutos/original/emutos/x/emutos-1024k-1.3/etos1024k.img}" --machine st --memsize "${MEM:-4}" \
  --monitor mono --sound off --mousewarp off --statusbar off --drive-led off --window --zoom 1 --borders off --frameskips 0 --fastfdc on \
  --printer "$W/run/printer.out" --harddrive "$W/c" "${auto[@]}" >"$W/run/hatari.log" 2>&1 &
echo $! > "$W/run/hatari.pid"
sleep 14
DISPLAY=:149 xdotool search --onlyvisible --class hatari 2>/dev/null | head -1 | while read w; do DISPLAY=:149 xdotool windowmove $w 0 0 windowfocus $w; done
rm -f "$W/run/position-149"
