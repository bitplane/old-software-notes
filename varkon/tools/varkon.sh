#!/bin/bash
# varkon.sh CMD... - the maker's start script, with our places filled in
export VARKON_ROOT=/varkon V=/varkon
export VARKON_MDF=$V/mdf/english VARKON_PID=/w/pid VARKON_ERM=$V/erm VARKON_DOC=$V/doc/english VARKON_LIB=$V/lib VARKON_TMP=/w/tmp VARKON_FNT=$V/cnf/fnt VARKON_PLT=/w/plt VARKON_ICO=$V/cnf/icons VARKON_TOL=$V/cnf/tol VARKON_INI=/w/ini VARKON_PRD=/w/app
export LD_LIBRARY_PATH=$V/bin:/oldusr/lib/libc5-compat LD_PRELOAD=/uname5.so
exec "$@"
