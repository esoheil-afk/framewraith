// Once per account, with 0.8.2. The version before gave the other monitors a clock with seconds.
// They redraw that monitor every second, and that made games stutter.
// The main taskbar is the one with the icons near the clock, and it keeps them.
panels().forEach(function (p) {
    if (p.widgets().some(function (w) { return w.type == "org.kde.plasma.systemtray" })) return
    p.widgets().forEach(function (w) {
        if (w.type != "org.kde.plasma.digitalclock") return
        w.currentConfigGroup = ["Appearance"]
        if (Number(w.readConfig("showSeconds", 1)) == 2) w.writeConfig("showSeconds", 0)
        print("seconds " + w.readConfig("showSeconds", "") + "\n")
    })
})
