#!/bin/bash
set -eu
for event in start stop; do
 f=/home/fpp/media/scripts/RKLightShows-$event.sh
 if grep -Fq '/opt/rklights-link/publish.py' "$f" 2>/dev/null; then rm -f "$f"; fi
done
rm -f /opt/rklights-link/publish.py /var/lib/rklights-link/status.json
echo 'Trek ook de statuscode op de website in.'
