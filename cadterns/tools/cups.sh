#!/bin/sh
# cups.sh start|stop - a private CUPS server with one printer, "Paper", that writes each job's
# PostScript into its spool: copy $WORK/box/cups/spool/d*-001 to read the pages (cupsd is not allowed
# to write the "file:" output under the home folder here, so print.ps never appears). Cadterns (a VB program)
# fails with "Error 91 ... GetDefaultPrinterTrap" when Windows has no printer at all.
. "$(dirname "$(readlink -f "$0")")/env.sh"
C="$BOX/cups"; S="$C/sock"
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
  CUPS_SERVER="$S" /usr/sbin/lpadmin -p Paper -E -v "file:$C/print.ps" -m drv:///sample.drv/generic.ppd -o PageSize=Letter
  CUPS_SERVER="$S" /usr/sbin/lpadmin -d Paper
  CUPS_SERVER="$S" lpstat -v -d;;
 stop)
  p=$(cat "$C/cupsd.pid"); case $(ps -o args= -p "$p") in *"$C/etc/cupsd.conf"*) kill "$p";; esac;;
 *) sed -n '2,5p' "$0";;
esac
