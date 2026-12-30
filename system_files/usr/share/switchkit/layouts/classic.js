// Windows 10 style: Start on the left, wide task buttons with window titles.
var panel = new Panel
panel.location = "bottom"
panel.height = 2 * Math.ceil(gridUnit * 2.4 / 2)
panel.lengthMode = "fill"
panel.floating = false
panel.hiding = "none"

var start = panel.addWidget("org.kde.plasma.kickoff")
start.currentConfigGroup = ["General"]
start.writeConfig("icon", "/usr/share/switchkit/art/logo-f.svg")
var tasks = panel.addWidget("org.kde.plasma.taskmanager")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", ["preferred://filemanager", "preferred://browser", "applications:steam.desktop", "applications:io.github.kolunmi.Bazaar.desktop"])
panel.addWidget("org.kde.plasma.marginsseparator")
var tray = panel.addWidget("org.kde.plasma.systemtray")
tray.currentConfigGroup = ["General"]
tray.writeConfig("shownItems", ["org.kde.plasma.battery"])   // the power setting, one click away
var clock = panel.addWidget("org.kde.plasma.digitalclock")
clock.currentConfigGroup = ["Appearance"]
clock.writeConfig("showSeconds", 2)
// 24-hour time everywhere. US systems get 12/24/2026, and so does the ISO's
// desktop ("C"). Other countries keep their own date order.
clock.writeConfig("use24hFormat", 2)
clock.writeConfig("enabledCalendarPlugins", ["holidaysevents"])   // holidays, of the country in the settings
if (/^C$|_US/.test(locale)) {
    clock.writeConfig("dateFormat", "custom")
    clock.writeConfig("customDateFormat", "MM/dd/yyyy")
}
panel.addWidget("org.kde.plasma.showdesktop")
