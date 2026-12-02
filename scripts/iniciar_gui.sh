#!/bin/sh
set -eu

exec xvfb-run -e /dev/stderr -a -s "-screen 0 1440x1000x24" sh -c '
    openbox &
    x11vnc -display "$DISPLAY" -localhost -rfbport 5900 -forever -shared -nopw &
    websockify --web=/usr/share/novnc 6080 127.0.0.1:5900 &
    exec python -u -m src.main
'
