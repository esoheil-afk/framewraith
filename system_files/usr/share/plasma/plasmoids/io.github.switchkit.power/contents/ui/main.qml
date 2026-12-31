// The Power button in the taskbar. A click opens the choices. "switchkit power" does the work.
import QtQuick
import QtQuick.Layouts
import org.kde.kirigami as Kirigami
import org.kde.plasma.components as PlasmaComponents
import org.kde.plasma.plasma5support as P5Support
import org.kde.plasma.plasmoid

PlasmoidItem {
    id: root

    // What someone picked, and what the PC is doing right now. With Auto those are two things.
    property string picked: "auto"
    property string now: "street"
    readonly property var names: ({ cruise: "Cruise", street: "Street", track: "Track" })
    readonly property var gears: [
        { id: "auto", command: "auto", title: "Auto", text: "Track while a game runs, Street the rest of the time" },
        { id: "cruise", command: "cruise", title: "Cruise", text: "Quiet and cool. Uses the least power" },
        { id: "street", command: "street", title: "Street", text: "Balanced, for every day" },
        { id: "track", command: "track", title: "Track", text: "Full speed all the time. Warmer and louder" }
    ]

    Plasmoid.icon: "switchkit-power-" + now
    toolTipMainText: "Power: " + names[now]
    toolTipSubText: picked == "auto" ? "Auto picks it. Click to change" : "Click to change"

    // Two small files say it all, so looking costs next to nothing.
    readonly property string question: "cat /etc/tuned/active_profile; echo; cat \"${XDG_CONFIG_HOME:-$HOME/.config}/switchkit/power\" 2> /dev/null; true"

    function understand(text) {
        const lines = text.split("\n").map(line => line.trim()).filter(line => line)
        const profile = lines.length ? lines[0] : ""
        now = profile.startsWith("throughput-performance") ? "track" : profile.startsWith("powersave") ? "cruise" : "street"
        const word = lines.length > 1 ? lines[lines.length - 1] : "auto"
        picked = ({ performance: "track", balanced: "street", eco: "cruise" })[word] || "auto"
    }

    P5Support.DataSource {
        id: shell
        engine: "executable"
        onNewData: (source, data) => {
            disconnectSource(source)
            if (source == root.question) root.understand(data["stdout"] || "")
            else connectSource(root.question)
        }
    }

    Timer {
        interval: root.expanded ? 1500 : 10000
        running: true
        repeat: true
        triggeredOnStart: true
        onTriggered: shell.connectSource(root.question)
    }

    Loader { id: keys; source: "keys.qml" }
    Connections {
        target: keys.item
        function onChanged(icon, text) {
            shell.connectSource("busctl --user call org.kde.plasmashell /org/kde/osdService org.kde.osdService showText ss " + icon + " '" + text + "'")
        }
    }

    compactRepresentation: MouseArea {
        hoverEnabled: true
        Accessible.name: root.toolTipMainText
        Accessible.role: Accessible.Button
        onClicked: root.expanded = !root.expanded
        Kirigami.Icon {
            anchors.centerIn: parent
            width: Math.min(parent.width, parent.height, Kirigami.Units.iconSizes.smallMedium)
            height: width
            source: "switchkit-power-" + root.now
            active: parent.containsMouse
        }
    }

    fullRepresentation: ColumnLayout {
        spacing: Kirigami.Units.smallSpacing
        Layout.minimumWidth: Kirigami.Units.gridUnit * 19
        Layout.preferredWidth: Kirigami.Units.gridUnit * 19
        Layout.minimumHeight: implicitHeight
        Layout.preferredHeight: implicitHeight
        Layout.maximumHeight: implicitHeight

        RowLayout {
            Layout.margins: Kirigami.Units.largeSpacing
            spacing: Kirigami.Units.largeSpacing
            Kirigami.Icon {
                source: "switchkit-power-" + root.now
                Layout.preferredWidth: Kirigami.Units.iconSizes.large
                Layout.preferredHeight: Kirigami.Units.iconSizes.large
            }
            ColumnLayout {
                spacing: 0
                PlasmaComponents.Label { text: root.names[root.now]; font.pointSize: Kirigami.Theme.defaultFont.pointSize * 1.5; font.bold: true }
                PlasmaComponents.Label { text: root.picked == "auto" ? "Picked by Auto" : "Picked by you"; opacity: 0.7 }
            }
        }

        Repeater {
            model: root.gears
            PlasmaComponents.ItemDelegate {
                id: gear
                required property var modelData
                Layout.fillWidth: true
                highlighted: root.picked == modelData.id
                Accessible.name: modelData.title + ". " + modelData.text
                onClicked: {
                    root.picked = modelData.id
                    shell.connectSource("switchkit power " + modelData.command + " quietly")
                }
                contentItem: RowLayout {
                    spacing: Kirigami.Units.largeSpacing
                    Kirigami.Icon {
                        source: gear.modelData.id == "auto" ? "switchkit-power-auto" : "switchkit-power-" + gear.modelData.id
                        Layout.preferredWidth: Kirigami.Units.iconSizes.medium
                        Layout.preferredHeight: Kirigami.Units.iconSizes.medium
                    }
                    ColumnLayout {
                        spacing: 0
                        Layout.fillWidth: true
                        PlasmaComponents.Label { text: gear.modelData.title; font.bold: true; Layout.fillWidth: true }
                        PlasmaComponents.Label { text: gear.modelData.text; opacity: 0.7; wrapMode: Text.WordWrap; Layout.fillWidth: true }
                    }
                }
            }
        }
    }
}
