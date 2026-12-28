#!/bin/sh
# cups.sh start|stop|get FILE - a private CUPS server with one printer, "Paper". Wild Things! cannot
# save, only print, so this is how its output is captured: the printer goes to /dev/null and the
# server keeps every job file. "get FILE" copies the PostScript of the newest job to FILE.
. "$(dirname "$(readlink -f "$0")")/env.sh"
C="$WORK/work/cups"; S="$C/sock"
case $1 in
 start)
  mkdir -p "$C/etc" "$C/spool/tmp" "$C/cache" "$C/state" "$C/log"
  cat > "$C/etc/cups-files.conf" <<E
ServerRoot $C/etc
RequestRoot $C/spool
TempDir $C/spool/tmp
CacheDir $C/cache
StateDir $C/state
ErrorLog $C/log/error_log
AccessLog $C/log/access_log
PageLog $C/log/page_log
FileDevice Yes
User $(id -un)
Group $(id -gn)
SystemGroup $(id -gn)
E
  cat > "$C/etc/cupsd.conf" <<E
Listen $S
Browsing Off
DefaultAuthType None
WebInterface No
PreserveJobFiles Yes
PreserveJobHistory Yes
MaxJobs 0
<Location />
  Order allow,deny
  Allow all
</Location>
<Location /admin>
  Order allow,deny
  Allow all
</Location>
<Policy default>
  <Limit All>
    Order allow,deny
    Allow all
  </Limit>
</Policy>
E
  setsid /usr/sbin/cupsd -f -c "$C/etc/cupsd.conf" -s "$C/etc/cups-files.conf" > "$C/log/stdout" 2>&1 < /dev/null &
  echo $! > "$C/cupsd.pid"; sleep 2
  CUPS_SERVER="$S" /usr/sbin/lpadmin -p Paper -E -v "file:/dev/null" -m drv:///sample.drv/generic.ppd -o PageSize=Letter
  CUPS_SERVER="$S" /usr/sbin/lpadmin -d Paper
  CUPS_SERVER="$S" lpstat -v -d;;
 get)
  f=$(ls "$C"/spool/d*-001 2>/dev/null | sort | tail -1)
  [ -n "$f" ] || { echo "no print job yet" >&2; exit 1; }
  cp "$f" "$2" && chmod 644 "$2" && echo "$f -> $2";;
 stop)
  p=$(cat "$C/cupsd.pid"); case $(ps -o args= -p "$p") in *"$C/etc/cupsd.conf"*) kill "$p";; esac;;
 *) sed -n '2,4p' "$0";;
esac
