#!/usr/bin/env bash
set -euo pipefail

display=${1:?supply the display used with start.sh}
case $display in
    ''|0|1|*[!0-9]*) echo "Refusing display :$display" >&2; exit 1 ;;
esac
work=${POWER_CADD_WORK:-$HOME/tmp/oc-try-power-cadd}
run=$work/run-$display
for process in dosbox xvfb; do
    pid_file=$run/$process.pid
    if [[ ! -f $pid_file ]]; then
        continue
    fi
    read -r pid <"$pid_file"
    if [[ ! $pid =~ ^[0-9]+$ || ! -r /proc/$pid/cmdline ]]; then
        continue
    fi
    mapfile -d '' -t args <"/proc/$pid/cmdline" || continue
    case $process in
        dosbox)
            [[ ${args[0]:-} = dosbox-x ]] || continue
            printf '%s\n' "${args[@]}" | grep -Fq "$(cd "$work" && pwd -P)/c" || continue
            ;;
        xvfb)
            [[ ${args[0]:-} = Xvfb && ${args[1]:-} = ":$display" ]] || continue
            ;;
    esac
    kill "$pid"
done
