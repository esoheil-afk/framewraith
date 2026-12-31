// Runs once on every account: puts the Power button in front of the icons near the clock.
// switchkit puts LAPTOP in front of this. A laptop keeps KDE's battery icon next to it.
var OURS = "io.github.switchkit.power"
panels().forEach(function (p) {
    var all = p.widgets()
    var tray = all.filter(function (w) { return w.type == "org.kde.plasma.systemtray" })[0]
    if (!tray) return
    if (!all.some(function (w) { return w.type == OURS })) {
        var at = tray.index
        p.addWidget(OURS).index = at
        print("power button\n")
    }
    if (!LAPTOP) {   // without a battery, KDE's icon is a second one for the same thing. It moves behind the arrow
        tray.currentConfigGroup = ["General"]
        var kde = "org.kde.plasma.battery"
        var shown = String(tray.readConfig("shownItems", "")).split(",").filter(function (i) { return i && i != kde })
        var hidden = String(tray.readConfig("hiddenItems", "")).split(",").filter(function (i) { return i && i != kde })
        tray.writeConfig("shownItems", shown)
        tray.writeConfig("hiddenItems", hidden.concat([kde]))
    }
})
