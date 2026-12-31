# shellcheck shell=bash
# The line you type on: the folder and an arrow. No user name and no PC name, so a picture
# of the terminal doesn't give them away. Connected from another PC, the name of this one
# shows, and so does "root", so nobody types in the wrong place.
# Anyone who sets PS1 in ~/.bashrc keeps their own: that file runs after this one.
if [ -n "${BASH_VERSION:-}" ] && [[ $- == *i* ]]; then
    __switchkit_line() {
        local failed=$1 place=${PWD##*/} arrow=$'\u279c' green=32 before=
        [ "$PWD" = "$HOME" ] && place=Home
        [ -z "$place" ] && place=/
        # The text screens without a desktop, and old languages, don't have the arrow.
        if [ "$TERM" = linux ] || [ "${#arrow}" != 1 ]; then arrow='>'; fi
        [ "$failed" = 0 ] || green=31
        [ -n "${SSH_CONNECTION:-}" ] && before="${HOSTNAME%%.*} "
        [ "$EUID" = 0 ] && before="${before}root "
        printf '\001\e[1;33m\002%s\001\e[0;1m\002%s \001\e[0;%sm\002%s\001\e[0m\002 ' "$before" "$place" "$green" "$arrow"
    }
    PS1='$(__switchkit_line $?)'
    PS2='  '

    # A mistyped word gets a plain answer, and the word that comes closest.
    if [ -x /usr/libexec/switchkit/not-found ]; then
        command_not_found_handle() { /usr/libexec/switchkit/not-found "$@"; return 127; }
    fi
fi
