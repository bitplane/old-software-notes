from h import *
PTS=[(18*(i+1), 24+27*j, 10+((i*7+j*11)%90)) for j in range(10) for i in range(20)]
new(); proj(taqpts=300); projok(); add(*PTS[:100]); save("many-100"); add(*PTS[100:]); save("many-200"); shot("many")
