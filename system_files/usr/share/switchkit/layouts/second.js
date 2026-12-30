// The taskbar on every other monitor. switchkit puts STYLE and SCREENS in front of this.
// Like in Windows: start, the open windows and the clock. The icons near the clock and
// "show desktop" stay on the main one. A monitor that has a panel already is left alone.
SCREENS.forEach(function (name) {
    var at = screenForConnector(name)
    if (at === undefined || at < 0) return
    if (panels().some(function (p) { return p.screen == at })) {
        print("has " + name + "\n")
        return
    }
    var bar = new Panel
    bar.screen = at
    if (bar.screen != at) {   // better none than two on the main monitor
        print("could not move " + name + " from " + bar.screen + " to " + at + "\n")
        bar.remove()
        return
    }
    bar.location = STYLE == "mac" ? "top" : "bottom"
    bar.height = 2 * Math.ceil(gridUnit * {windows: 2.6, classic: 2.4, mac: 1.5}[STYLE] / 2)
    bar.lengthMode = "fill"
    bar.floating = false
    bar.hiding = "none"
    if (STYLE == "windows") bar.addWidget("org.kde.plasma.panelspacer")
    var start = bar.addWidget("org.kde.plasma.kickoff")
    start.currentConfigGroup = ["General"]
    start.writeConfig("icon", "/usr/share/switchkit/art/logo-f.svg")
    if (STYLE == "mac") {
        bar.addWidget("org.kde.plasma.appmenu")
    } else {
        var tasks = bar.addWidget(STYLE == "classic" ? "org.kde.plasma.taskmanager" : "org.kde.plasma.icontasks")
        tasks.currentConfigGroup = ["General"]
        tasks.writeConfig("launchers", PINS)
    }
    if (STYLE != "classic") bar.addWidget("org.kde.plasma.panelspacer")
    var clock = bar.addWidget("org.kde.plasma.digitalclock")
    clock.currentConfigGroup = ["Appearance"]
    clock.writeConfig("showSeconds", 2)
    clock.writeConfig("use24hFormat", 2)
    clock.writeConfig("enabledCalendarPlugins", ["holidaysevents"])
    if (/^C$|_US/.test(locale)) {
        clock.writeConfig("dateFormat", "custom")
        clock.writeConfig("customDateFormat", "MM/dd/yyyy")
    }
    print("has " + name + " new\n")
})
