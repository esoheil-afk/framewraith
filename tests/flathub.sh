#!/usr/bin/env bash
# Checks that every app we offer still exists on Flathub. Needs internet.
set -euo pipefail
cd "$(dirname "$0")/.."
missing=0
ids=$({ system_files/usr/libexec/switchkit/install-flatpaks --list
    jq -r '.apps[].flatpak // empty' system_files/usr/share/switchkit/apps.json; } | sort -u)
for id in $ids; do
    if curl -fsS --retry 3 -o /dev/null "https://flathub.org/api/v2/appstream/$id"; then
        echo "ok       $id"
    else
        echo "MISSING  $id"
        missing=1
    fi
done
exit "$missing"
