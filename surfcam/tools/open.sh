# open.sh - after a restart, open every file of the set from c:\o and take a picture (title bar shows which file is open)
cd ~/work/surfcam; export PATH=$PWD/tools:$PATH DISPLAY=:525; bash restart.sh
mkdir -p pics
m 'get:c:\o\empty.dem' w:1 k:Escape
for f in $(cd box/pfx/drive_c/o && ls | sort); do
  m "get:c:\\o\\$f" w:.5 k:Escape
  case $f in line-negative.*|line-huge.*|line-tiny.*|ellipse.dsn|many.dsn) m g:df w:1 k:Escape;; esac
  m k:Escape m:1015,760 w:.4; import -display :525 -window root +dither -colors 32 PNG8:pics/$f.png; echo "done $f"
done
echo ALL; pz
