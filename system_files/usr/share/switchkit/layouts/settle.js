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
// The car wallpapers come in several shapes now. The desktop picks the one that fits.
desktops().forEach(function (d) {
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    var ours = /(?:switchkit\/art\/wallpaper-|\/wallpapers\/[^\/]+-)(gaming|work)\.jpg$/.exec(String(d.readConfig("Image", "")))
    if (ours) {
        d.writeConfig("Image", "file:///usr/share/wallpapers/switchkit-" + ours[1] + "/")
        print("wallpaper " + ours[1] + "\n")
    }
})
