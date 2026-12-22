// Windows 10 style: Start on the left, wide task buttons with window titles.
var panel = new Panel
panel.location = "bottom"
panel.height = 2 * Math.ceil(gridUnit * 2.4 / 2)
panel.lengthMode = "fill"
panel.floating = false
panel.hiding = "none"

var start = panel.addWidget("org.kde.plasma.kickoff")
start.currentConfigGroup = ["General"]
start.writeConfig("icon", "/usr/share/switchkit/art/logo.svg")
var tasks = panel.addWidget("org.kde.plasma.taskmanager")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", ["preferred://filemanager", "preferred://browser", "applications:steam.desktop", "applications:io.github.kolunmi.Bazaar.desktop"])
panel.addWidget("org.kde.plasma.marginsseparator")
panel.addWidget("org.kde.plasma.systemtray")
panel.addWidget("org.kde.plasma.digitalclock")
panel.addWidget("org.kde.plasma.showdesktop")
