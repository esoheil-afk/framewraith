#!/bin/sh
# The desktop keeps a copy of every icon it has shown. On this system all files have the
# same date, so it never notices a new one. After an update it starts with an empty copy.
switchkit_now="$(tr ' ' '\n' < /proc/cmdline | sed -n 's/^ostree=//p')"
switchkit_seen="${XDG_CACHE_HOME:-$HOME/.cache}/switchkit/icons-of"
if [ -n "$switchkit_now" ] && [ "$(cat "$switchkit_seen" 2>/dev/null)" != "$switchkit_now" ]; then
    rm -f "${XDG_CACHE_HOME:-$HOME/.cache}/icon-cache.kcache"
    mkdir -p "${switchkit_seen%/*}" && printf '%s\n' "$switchkit_now" > "$switchkit_seen"
fi
unset switchkit_now switchkit_seen
