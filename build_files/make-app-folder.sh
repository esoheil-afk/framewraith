#!/usr/bin/env bash
# Builds the "Get your Windows apps" folder that new accounts get on their
# desktop: one icon per app, double-click to install.
set -euo pipefail
OUT="${1:?Usage: make-app-folder.sh OUTPUT_DIR}"
AI="$OUT/Optional AI apps"
mkdir -p "$AI"

icon() { # folder, name, comment, icon, command
    printf '[Desktop Entry]\nType=Application\nName=%s\nComment=%s\nIcon=%s\nExec=%s\nTerminal=false\n' \
        "$2" "$3" "$4" "$5" > "$1/$2.desktop"
    # KDE asks "are you sure?" about icons that aren't marked as programs.
    chmod 0755 "$1/$2.desktop"
}
app() { icon "$OUT" "Install $1" "Double-click to install $1" "$3" "/usr/libexec/switchkit/install-window ujust install-set $2"; }
site() { icon "$OUT" "$1 (opens in your browser)" "$1 on the web" "$3" "xdg-open $2"; }

app "Discord" discord system-software-install
app "Telegram" telegram system-software-install
app "Zoom" zoom system-software-install
app "Slack" slack system-software-install
app "Signal" signal system-software-install
app "AnyDesk" anydesk system-software-install
app "RustDesk" rustdesk system-software-install
app "Brave" brave system-software-install
app "Google Chrome" chrome system-software-install
app "Spotify" spotify system-software-install
app "OBS Studio" obs system-software-install
app "VLC" vlc system-software-install
app "ONLYOFFICE" onlyoffice system-software-install
app "Thunderbird" thunderbird system-software-install
site "Microsoft Teams" https://teams.microsoft.com internet-web-browser
site "WhatsApp" https://web.whatsapp.com internet-web-browser
site "YouTube" https://www.youtube.com internet-web-browser
site "YouTube Music" https://music.youtube.com internet-web-browser
site "Amazon Music" https://music.amazon.com internet-web-browser
site "TeamViewer" https://web.teamviewer.com internet-web-browser

icon "$AI" "Install Claude" "Anthropic's app, in beta on Linux" system-software-install "/usr/libexec/switchkit/install-window ujust install-claude"
icon "$AI" "Install ChatGPT" "OpenAI's app, in preview on Linux" system-software-install "/usr/libexec/switchkit/install-window ujust install-chatgpt"
