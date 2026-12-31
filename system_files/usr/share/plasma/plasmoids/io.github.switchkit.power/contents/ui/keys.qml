// Says it on the screen for a moment when Num Lock or Caps Lock changes, like many laptops do.
// In a file of its own: if KDE ever drops this part, the Power button still works.
import QtQuick
import org.kde.plasma.private.keyboardindicator as Keyboard

Item {
    id: keys
    signal changed(string icon, string text)
    property bool ready: false   // not for what happens while someone signs in

    Timer { interval: 8000; running: true; onTriggered: keys.ready = true }
    Keyboard.KeyState {
        key: Qt.Key_NumLock
        onLockedChanged: if (keys.ready) keys.changed("input-num-on", locked ? "Num Lock is on" : "Num Lock is off")
    }
    Keyboard.KeyState {
        key: Qt.Key_CapsLock
        onLockedChanged: if (keys.ready) keys.changed("input-caps-on", locked ? "Caps Lock is on" : "Caps Lock is off")
    }
}
