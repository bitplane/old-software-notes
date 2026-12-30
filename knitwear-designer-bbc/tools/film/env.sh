# W: the work folder (holds scripts/, emu/b-em, unpack/knit.ssd, rec/, wavs/). SHOP: the workshop.
W=${W:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}; N=${N:-319}; export DISPLAY=:$N
SHOP=${SHOP:-~/oldcad-data}
