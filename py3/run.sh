#!/bin/sh
# Sets up the venv on first run, then launches Mp3nize. Usage: ./run.sh [file.mp3 | directory]
cd "$(dirname "$0")" || exit 1

[ -d .venv ] || { uv venv -q && uv pip install -q mutagen pillow; } || exit 1

# uv's bundled Python has a stale Tcl/Tk path baked in; point it at the copy in its own lib dir
LIB="$(.venv/bin/python -c 'import sys; print(sys.base_prefix)')/lib"
[ -d "$LIB/tcl9.0" ] && export TCL_LIBRARY="$LIB/tcl9.0" TK_LIBRARY="$LIB/tk9.0"

exec .venv/bin/python app.py "$@"
