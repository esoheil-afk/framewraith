#!/usr/bin/env python3
"""Power Switch for Framewraith: Balanced or Performance, with one click.

The first start puts it in the start menu. To remove it again:
    python3 ~/.local/share/power-switch/power-switch.py --remove
"""
import shutil
import subprocess
import sys
import threading
from pathlib import Path

import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Adw, GLib, Gtk  # noqa: E402

MODES = {
    "balanced-bazzite": ("Balanced", "Cooler and quieter. For everyday use.", "power-profile-balanced-symbolic"),
    "throughput-performance-bazzite": ("Performance", "Full speed for games. Warmer and louder.", "power-profile-performance-symbolic"),
}
HOME = Path.home() / ".local/share"
APP = HOME / "power-switch/power-switch.py"
ID = "com.framewraith.PowerSwitch"
ENTRY = HOME / f"applications/{ID}.desktop"  # the same name as the app, or the taskbar shows a W


def install():
    if Path(__file__).resolve() == APP:
        return
    APP.parent.mkdir(parents=True, exist_ok=True)
    ENTRY.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(__file__, APP)
    (HOME / "applications/power-switch.desktop").unlink(missing_ok=True)  # the first try
    ENTRY.write_text(f'[Desktop Entry]\nType=Application\nName=Power Switch\n'
                     f'Comment=Balanced or Performance\nExec=python3 "{APP}"\n'
                     'Icon=preferences-system-power\nTerminal=false\nCategories=Settings;\n', encoding="utf-8")


def tuned(*what):
    """Returns (worked, text). Without a window of its own, and never waits forever."""
    try:
        done = subprocess.run(["tuned-adm", *what], capture_output=True, text=True, timeout=60)
        return done.returncode == 0, (done.stdout + done.stderr).strip()
    except (OSError, subprocess.TimeoutExpired) as problem:
        return False, str(problem)


def active():
    worked, text = tuned("active")
    return text.partition("Current active profile:")[2].strip() if worked else ""


class Window(Adw.ApplicationWindow):
    def __init__(self, app):
        super().__init__(application=app, title="Power Switch", default_width=420, resizable=False)
        self.group = Adw.PreferencesGroup(margin_top=12, margin_bottom=20, margin_start=18, margin_end=18)
        self.checks, first = {}, None
        for mode, (name, about, icon) in MODES.items():
            check = Gtk.CheckButton(valign=Gtk.Align.CENTER, group=first)
            first = first or check
            row = Adw.ActionRow(title=name, subtitle=about, activatable_widget=check)
            if Gtk.IconTheme.get_for_display(self.get_display()).has_icon(icon):  # KDE has no such icons
                row.add_prefix(Gtk.Image(icon_name=icon, pixel_size=24))
            row.add_suffix(check)
            check.connect("toggled", self.picked, mode)
            self.checks[mode] = check
            self.group.add(row)
        self.toasts = Adw.ToastOverlay(child=self.group)
        view = Adw.ToolbarView(content=self.toasts)
        view.add_top_bar(Adw.HeaderBar())
        self.set_content(view)
        self.quiet = False
        self.show_active()

    def show_active(self):
        now, self.quiet = active(), True
        for mode, check in self.checks.items():
            check.set_active(mode == now)
        self.quiet = False
        if now not in MODES:
            self.say(f"Set to something else now: {now or 'unknown'}")

    def picked(self, check, mode):
        if self.quiet or not check.get_active():
            return
        self.group.set_sensitive(False)
        threading.Thread(target=lambda: GLib.idle_add(self.finished, mode, *tuned("profile", mode)), daemon=True).start()

    def finished(self, mode, worked, text):
        self.group.set_sensitive(True)
        self.show_active()                       # what the system says, not what was clicked
        if active() == mode:
            self.say(f"{MODES[mode][0]} is on")
        else:
            self.say("That didn't work" + (f": {text.splitlines()[-1][:80]}" if text else ""))
        return False

    def say(self, text):
        self.toasts.add_toast(Adw.Toast(title=GLib.markup_escape_text(text), timeout=3))


def start(app):
    (app.get_active_window() or Window(app)).present()


if __name__ == "__main__":
    if "--remove" in sys.argv:
        ENTRY.unlink(missing_ok=True)
        shutil.rmtree(APP.parent, ignore_errors=True)
        sys.exit("Power Switch is removed.")
    install()
    Adw.StyleManager.get_default().set_color_scheme(Adw.ColorScheme.PREFER_DARK)
    app = Adw.Application(application_id=ID)
    app.connect("activate", start)
    app.run()
