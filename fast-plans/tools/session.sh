# inside the sandbox: run whatever is put in cmd/next.sh, so wine stays up between calls
cd "$(dirname "$(dirname "$(readlink -f "$0")")")"
while :; do
  if [ -f cmd/next.sh ]; then mv cmd/next.sh cmd/run.sh; bash cmd/run.sh >cmd/out.log 2>&1; touch cmd/done; fi
  sleep 0.3
done
