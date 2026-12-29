cd $HOME/work/cpc-cobra-3d-studio; D=168; . kit/cpc-drive.sh; cpc_focus; cpc_quit; sleep 2
for f in cap32.pid openbox.pid xvfb.pid; do p=$(cat $f); kill $p 2>/dev/null; sleep 1; kill -0 $p 2>/dev/null && echo "still running $f $p" || echo "stopped $f"; done
pgrep -af 'Xvfb :168|oc-try-cpc-cobra-3d-studio/kit/cap32 ' || echo none-left
