# run.sh 'command'  - run a command inside the sandbox session and print its output
W=$(dirname "$(dirname "$(readlink -f "$0")")"); rm -f "$W/cmd/done"; printf '%s\n' "$1" >"$W/cmd/tmp.sh"; mv "$W/cmd/tmp.sh" "$W/cmd/next.sh"
for _ in $(seq 400); do [ -f "$W/cmd/done" ] && break; sleep 0.3; done; cat "$W/cmd/out.log"
