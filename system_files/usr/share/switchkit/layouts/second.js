// The taskbar on every other monitor. switchkit puts STYLE and SCREENS in front of this.
// Like in Windows: start, the open windows and the clock. The icons near the clock and
// "show desktop" stay on the main one. A monitor that has a panel already is left alone.
var hours = /^C$|_US/.test(locale) ? 0 : 1   // like the main clock, the one next to the icons
panels().forEach(function (p) {
    if (!p.widgets().some(function (w) { return w.type == "org.kde.plasma.systemtray" })) return
    p.widgets().forEach(function (w) {
        if (w.type != "org.kde.plasma.digitalclock") return
        w.currentConfigGroup = ["Appearance"]
        hours = Number(w.readConfig("use24hFormat", 1))
    })
})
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
    bar.height = 2 * Math.ceil(gridUnit * {windows: 2.6, classic: 2.4, mac: 1.7}[STYLE] / 2)
    bar.lengthMode = "fill"
    bar.floating = false
    bar.hiding = "none"
    if (STYLE == "windows") bar.addWidget("org.kde.plasma.panelspacer")
    var start = bar.addWidget("org.kde.plasma.kickoff")
    start.currentConfigGroup = ["General"]
    start.writeConfig("icon", "/usr/share/switchkit/art/logo-f.svg")
    if (STYLE == "mac") {
        start.writeConfig("menuLabel", "Menu")
        bar.addWidget("org.kde.plasma.appmenu")
    } else {
        var tasks = bar.addWidget(STYLE == "classic" ? "org.kde.plasma.taskmanager" : "org.kde.plasma.icontasks")
        tasks.currentConfigGroup = ["General"]
        tasks.writeConfig("launchers", PINS)
    }
    if (STYLE != "classic") bar.addWidget("org.kde.plasma.panelspacer")
    var clock = bar.addWidget("org.kde.plasma.digitalclock")
    clock.currentConfigGroup = ["Appearance"]
    // No seconds here: they redraw this monitor every second, also while a game runs on the
    // main one. On a 2019 PC that cost 2 to 3 frames, and it stuttered.
    clock.writeConfig("showSeconds", 0)
    if (STYLE == "mac") clock.writeConfig("dateDisplayFormat", 1)
    clock.writeConfig("use24hFormat", hours)
    clock.writeConfig("enabledCalendarPlugins", ["holidaysevents"])
    if (/^C$|_US/.test(locale)) {
        clock.writeConfig("dateFormat", "custom")
        clock.writeConfig("customDateFormat", "MM/dd/yyyy")
    }
    print("has " + name + " new\n")
})
