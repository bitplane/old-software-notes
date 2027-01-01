# settings for the ME10 scripts (source it)
N=${ME_DISPLAY:-196}
J=${ME_WORK:-~/work/cocreate-drafting}     # work folder: wine/ prefix, shots/
WORKSHOP=${WORKSHOP:-$(cd "$(dirname "${BASH_SOURCE[0]}")/../../../../.." && pwd)}   # the folder with programs/ and tools/
export DISPLAY=:$N
