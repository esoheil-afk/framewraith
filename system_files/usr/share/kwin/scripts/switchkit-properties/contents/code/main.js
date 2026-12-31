// Right click on This PC, Properties: KDE shows facts about the icon's little file. Sam wanted
// the drive there, like people expect from Windows (December 30). KDE can't swap that window for
// one icon, so this closes it as it opens and starts ours. It does nothing the rest of the time.
var asked = 0;

function came(window) {
    var title = String(window.caption);
    // KDE puts the program's name behind the title, like "Properties for This PC.desktop — KIO Client".
    // Only the programs that show this window count, so the file can still be opened in an editor.
    if (/This PC\.desktop(\W*| \u2014 [^\u2014]*)$/.test(title) && /plasmashell|dolphin|kioclient/.test(String(window.resourceClass))) {
        window.opacity = 0;   // so it doesn't flash
        window.closeWindow();
        asked = Date.now();
        callDBus("org.freedesktop.systemd1", "/org/freedesktop/systemd1", "org.freedesktop.systemd1.Manager",
                 "StartUnit", "switchkit-properties.service", "replace");
    } else if (/switchkit/.test(String(window.resourceClass)) && / Properties$/.test(title) && Date.now() - asked < 15000) {
        asked = 0;
        workspace.activeWindow = window;   // nobody clicked on it, so KDE might leave it at the back
    }
}

workspace.windowAdded.connect(came);
