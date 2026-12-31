// Runs once on every account, for what newer versions add to a taskbar that is there already.
// Only touches what nobody has set.
panels().forEach(function (p) {
    p.widgets().forEach(function (w) {
        if (w.type == "org.kde.plasma.systemtray") {
            // The power icon is always near the clock. KDE hides it while the setting is Balanced.
            var power = "org.kde.plasma.battery"
            w.currentConfigGroup = ["General"]
            var shown = String(w.readConfig("shownItems", "")).split(",").filter(function (i) { return i })
            var hidden = String(w.readConfig("hiddenItems", "")).split(",")
            if (shown.indexOf(power) < 0 && hidden.indexOf(power) < 0) w.writeConfig("shownItems", shown.concat([power]))
            print("power " + w.readConfig("shownItems", "") + "\n")
        }
        if (w.type == "org.kde.plasma.digitalclock") {
            w.currentConfigGroup = ["Appearance"]
            if (!String(w.readConfig("enabledCalendarPlugins", ""))) w.writeConfig("enabledCalendarPlugins", ["holidaysevents"])
            print("holidays " + w.readConfig("enabledCalendarPlugins", "") + "\n")
        }
    })
})
