# hidden-display.sh - source this before starting an emulator, so it can never open on the real desktop.
# SDL falls back to Wayland when the Xvfb display isn't ready; with this it refuses to start instead.
unset WAYLAND_DISPLAY WAYLAND_SOCKET
export SDL_VIDEODRIVER=x11 SDL_AUDIODRIVER=dummy ALSOFT_DRIVERS=null
# No GameMode (it switches the CPU to full speed), screensaver or notification calls to the desktop.
export DBUS_SESSION_BUS_ADDRESS=unix:path=/nonexistent
hidden_ready() {  # hidden_ready NUM - wait up to 10 s for display :NUM, and fail if it never answers
    case $1 in ''|0|1) echo "refusing display :$1" >&2; return 1;; esac
    for _ in $(seq 50); do xdpyinfo -display ":$1" >/dev/null 2>&1 && return 0; sleep .2; done
    echo "display :$1 never came up" >&2; return 1
}
