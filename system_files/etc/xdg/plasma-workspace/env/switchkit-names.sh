#!/bin/sh
# KDE puts a program's own name in its title bar: "Home - Dolphin". Two very small
# translations, from English to English, make that "Files" and "Terminal". See build.sh.
case "${LC_ALL:-${LC_MESSAGES:-$LANG}}:$LANGUAGE" in
    en_US*: | en_US*:en_US | en_US*:en_US.UTF-8) export LANGUAGE="en_US@switchkit:en_US" ;;
esac
