#!/bin/bash
# Launch the prepared evaluation copy on a caller-supplied hidden X server.
set -euo pipefail

if (( $# < 2 )); then
    echo "usage: $0 JOB-DIRECTORY HIDDEN-DISPLAY-NUMBER [WINDOWS-DRAWING-PATH]" >&2
    exit 2
fi
work=$(realpath "$1")
display=$2
shift 2
if [[ ! $display =~ ^[1-9][0-9]{2,4}$ ]]; then
    echo "Use a dedicated hidden X display number with at least three digits." >&2
    exit 2
fi
socket="/tmp/.X11-unix/X$display"
exe='C:\Corel\Visual CADD\vcadd32.exe'
if [[ ! -S $socket || ! -d $work/wine-cad || ! -f $work/compat-comdlg32.dll ]]; then
    echo "The hidden display, private wine-cad prefix and compat-comdlg32.dll must be ready." >&2
    exit 1
fi
ulimit -c 0
exec bwrap --ro-bind /usr /usr --ro-bind /opt/wine-stable /opt/wine-stable \
    --ro-bind "$work/compat-comdlg32.dll" /opt/wine-stable/lib/wine/i386-windows/comdlg32.dll \
    --ro-bind /etc /etc --symlink usr/lib /lib --symlink usr/lib64 /lib64 \
    --symlink usr/bin /bin --proc /proc --dev /dev \
    --tmpfs /tmp --dir /tmp/.X11-unix --ro-bind "$socket" "$socket" \
    --bind "$work" /work --unshare-net --unshare-ipc --die-with-parent \
    --clearenv --setenv PATH /usr/bin:/opt/wine-stable/bin \
    --setenv HOME /work --setenv USER user --setenv LOGNAME user \
    --setenv WINEPREFIX /work/wine-cad --setenv WINEDEBUG "${WINEDEBUG:--all}" \
    --setenv WINEDLLOVERRIDES 'winemenubuilder.exe=d;mscoree=d;mshtml=d' \
    --setenv FONTCONFIG_FILE /work/boxed-fonts.conf --setenv DISPLAY ":$display" \
    --chdir '/work/wine-cad/drive_c/Corel/Visual CADD' wine "$exe" "$@"
