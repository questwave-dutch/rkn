#!/bin/bash
set -euo pipefail
test "$(id -u)" = 0 || { echo "Start als root op de eigen FPP-installatie."; exit 1; }
id fpp >/dev/null
cd "$(dirname "$0")/.."
dest=/home/fpp/media/scripts
test -d "$dest"
install -d -m 750 -o root -g fpp /opt/rklights-link
install -m 640 -o root -g fpp publish.py /opt/rklights-link/
install -d -m 700 -o fpp -g fpp /var/lib/rklights-link
for event in start stop; do
  f="$dest/RKLightShows-$event.sh"
  if test -e "$f" && ! grep -Fq '/opt/rklights-link/publish.py' "$f"; then echo "$f bestaat al."; exit 1; fi
  tmp=$(mktemp)
  printf '#!/bin/sh\nexec /usr/bin/python3 -I /opt/rklights-link/publish.py %s\n' "$event" > "$tmp"
  install -m 755 -o root -g root "$tmp" "$f"
  rm -f "$tmp"
done
echo 'Stel de statuskoppeling in via de opdracht in LEESMIJ.md.'
