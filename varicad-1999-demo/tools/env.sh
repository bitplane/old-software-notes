# settings, sourced by the other scripts. Override J (work folder), D (display), SHOP (workshop) if needed.
J=${J:-$HOME/tmp/oc-learn-varicad-1999-demo}
D=${D:-179}
SHOP=${SHOP:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../../.." && pwd)}
export WINEPREFIX=$J/wineprefix WINEDEBUG=fixme-all
