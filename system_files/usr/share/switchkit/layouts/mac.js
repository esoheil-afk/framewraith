// Mac style: menu bar on top, floating dock at the bottom.
var bar = new Panel
bar.location = "top"
bar.height = 2 * Math.ceil(gridUnit * 1.5 / 2)
bar.lengthMode = "fill"
bar.floating = false
bar.hiding = "none"
var start = bar.addWidget("org.kde.plasma.kickoff")
start.currentConfigGroup = ["General"]
start.writeConfig("icon", "/usr/share/switchkit/art/logo-f.svg")
bar.addWidget("org.kde.plasma.appmenu")
bar.addWidget("org.kde.plasma.panelspacer")
var tray = bar.addWidget("org.kde.plasma.systemtray")
tray.currentConfigGroup = ["General"]
tray.writeConfig("shownItems", ["org.kde.plasma.battery"])   // the power setting, one click away
var clock = bar.addWidget("org.kde.plasma.digitalclock")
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

var dock = new Panel
dock.location = "bottom"
dock.height = 2 * Math.ceil(gridUnit * 3.2 / 2)
dock.alignment = "center"
dock.lengthMode = "fit"
dock.floating = true
dock.hiding = "dodgewindows"
var tasks = dock.addWidget("org.kde.plasma.icontasks")
tasks.currentConfigGroup = ["General"]
tasks.writeConfig("launchers", ["preferred://filemanager", "preferred://browser", "applications:steam.desktop", "applications:io.github.kolunmi.Bazaar.desktop", "applications:systemsettings.desktop"])
dock.addWidget("org.kde.plasma.trash")
