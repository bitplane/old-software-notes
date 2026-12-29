# settings, sourced by the other scripts. V=98 or 97 picks the version.
J=${J:-$HOME/tmp/oc-learn-varicad-9798}
D=${D:-220}
V=${V:-98}
SHOP=${SHOP:-$PWD}   # the workshop folder; x starts there
export WINEPREFIX=$J/p$V WINEDEBUG=-all
