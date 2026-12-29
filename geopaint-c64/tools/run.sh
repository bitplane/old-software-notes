# tools/box bash ex/run.sh step.py
cd $HOME/work/geopaint-c64/ex; timeout ${T:-110} python3 -c "
import sys; sys.path.insert(0,'.'); from lib import *; focus(); exec(open('$1').read())"
