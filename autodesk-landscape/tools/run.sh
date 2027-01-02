#!/bin/bash
# run.sh SHOT ACTION...: call m.sh in the box from outside. Copy run.sh and m.sh into the work folder; set SHOP.
W=${W:?set W to the work folder}
exec ${SHOP:?set SHOP to the workshop folder}/tools/box timeout ${T:-150} env W=$W bash $W/m.sh "$@"
