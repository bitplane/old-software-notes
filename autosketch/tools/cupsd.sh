# inside the sandbox: private print server on a socket in the work folder, then the program
W=$(cd "$(dirname "$0")/.." && pwd)
C=$W/cups
printf 'Listen %s/sock\nBrowsing Off\nDefaultAuthType None\nWebInterface No\n<Location />\nOrder allow,deny\nAllow all\n</Location>\n<Policy default>\n<Limit All>\nOrder allow,deny\nAllow all\n</Limit>\n</Policy>\n' $C > $C/cupsd.conf
printf 'ServerRoot %s\nRequestRoot %s/spool\nTempDir %s/spool/tmp\nCacheDir %s/cache\nStateDir %s/state\nErrorLog %s/error.log\nAccessLog %s/access.log\nPageLog %s/page.log\nFileDevice Yes\n' $C $C $C $C $C $C $C $C > $C/cups-files.conf
/usr/sbin/cupsd -f -c $C/cupsd.conf -s $C/cups-files.conf > $C/cupsd.out 2>&1 &
sleep 2
export CUPS_SERVER=$C/sock
lpstat -p -d > $C/lpstat.txt 2>&1
cd "$W/pfx/drive_c/Program Files (x86)/Autodesk/AutoSketch" && wine SKETCH.EXE; wineserver -w
