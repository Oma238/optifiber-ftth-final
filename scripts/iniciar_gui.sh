#!/bin/sh
set -eu

export DISPLAY=:99
echo "Iniciando pantalla virtual en $DISPLAY"

Xvfb "$DISPLAY" -screen 0 1440x1000x24 -nolisten tcp -ac &
XVFB_PID=$!

intento=0
until xdpyinfo -display "$DISPLAY" >/dev/null 2>&1; do
    kill -0 "$XVFB_PID" || exit 1
    intento=$((intento + 1))
    if [ "$intento" -ge 30 ]; then
        echo "ERROR: Xvfb no esta disponible" >&2
        exit 1
    fi
    sleep 1
done

echo "Pantalla virtual disponible"

openbox &

x11vnc -display "$DISPLAY" -localhost -rfbport 5900 -forever -shared -nopw &

websockify --web=/usr/share/novnc 6080 127.0.0.1:5900 &

echo "Iniciando OptiFiber"

exec python -u -m src.main
