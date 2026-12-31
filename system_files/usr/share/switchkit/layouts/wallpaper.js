// The car wallpapers come in three shapes. Each monitor gets the one that fits, so the car isn't
// cut off on a tall one. KDE should do this by itself, but Sam's tall monitor got the wide one.
// Runs at every sign-in and when a monitor is plugged in. Any other wallpaper is left alone.
desktops().forEach(function (d) {
    if (d.screen < 0) return
    var size = screenGeometry(d.screen)
    if (!size || !size.width || !size.height) return
    d.currentConfigGroup = ["Wallpaper", "org.kde.image", "General"]
    var now = String(d.readConfig("Image", ""))
    var ours = /(?:switchkit\/art\/wallpaper-|\/wallpapers\/[^\/]+-)(gaming|work)(?:-wide|-tall)?(?:\.jpg|\/)?$/.exec(now)
    if (!ours) return
    var ratio = size.width / size.height
    var fits = "file:///usr/share/switchkit/art/wallpaper-" + ours[1] + (ratio < 1 ? "-tall" : ratio > 2.05 ? "-wide" : "") + ".jpg"
    if (now != fits) d.writeConfig("Image", fits)
    print("wallpaper " + d.screen + " " + fits + "\n")
})
