#!/bin/bash
# raw-watch.sh: tells you when files are waiting in the in-tray (raw/).
# Run by a macOS LaunchAgent whenever raw/ changes (WatchPaths) and every 30 minutes as a safety net.
# It never moves, reads or uploads anything: it only counts files and shows a notification.
# To make it also run the filing for you, ask Claude to switch on auto-ingest (opt-in).
RAW="$1"
[ -d "$RAW" ] || exit 0
# Count real items; ignore the README and hidden files.
n=$(find "$RAW" -mindepth 1 -maxdepth 3 -not -name 'README.md' -not -name '.*' -not -path '*/.*' | head -200 | wc -l | tr -d ' ')
[ "$n" -gt 0 ] || exit 0
osascript -e "display notification \"$n item(s) in your in-tray. Open Claude and say: process my raw\" with title \"AIOS in-tray\"" 2>/dev/null
exit 0
