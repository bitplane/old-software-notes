. "$(dirname "$0")/env.sh"
for n in vc ${ALL:+openbox xvfb}; do
  p=$(cat $J/$n.pid 2>/dev/null) || continue
  if [ -d /proc/$p ] && tr '\0' ' ' </proc/$p/cmdline | grep -qE "$J|openbox|Xvfb :$D"; then kill $p && echo stopped $n $p; sleep 2; fi
done
pgrep -af "$J/wineprefix" | grep -v stop.sh | cut -c1-100 | head
