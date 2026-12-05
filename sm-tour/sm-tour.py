#!/data/data/com.termux/files/usr/bin/python3
#
# SM Tour - welcome screen, feature tour and user manual for SM-OS
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.
#
# Author     : @sazidmehmud (SM MEHMUD)
# License    : GPL-v3
# Part of    : sazidmehmud/SM-OS
# Repository : https://github.com/sazidmehmud/SM-OS
#
# Usage:
#   sm-tour               open the tour window
#   sm-tour --autostart   used by the desktop autostart entry; opens the window
#                         only if "Show at startup" is switched on

import fcntl
import json
import os
import shutil
import subprocess
import sys
import time

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk, Pango  # noqa: E402

# ----------------------------------------------------------------------------
# Edit this block to change the "About Developer" page
# ----------------------------------------------------------------------------
APP_NAME = "SM Tour"
APP_VERSION = "1.0"
OS_NAME = "SM-OS"
DEV_NAME = "SM MEHMUD"
DEV_HANDLE = "@SmMehmud18"
DEV_TELEGRAM = "https://t.me/SmMehmud18"
DEV_GITHUB = "https://github.com/sazidmehmud"
REPO_URL = "https://github.com/sazidmehmud/SM-OS"
ISSUES_URL = REPO_URL + "/issues"
DOCS_URL = REPO_URL + "/blob/main/docs/"
UPSTREAM_URL = "https://github.com/sabamdarif/termux-desktop"

DEV_ROLE = "Creator of SM-OS"
DEV_BIO = (
    "Hi, I'm SM MEHMUD. I build SM-OS to make a real Linux desktop feel at home "
    "on an Android phone: one command, a clean desktop, and everything you need "
    "to start working, learning and tinkering, right in your pocket."
)
OS_ABOUT = (
    "SM-OS turns Termux into a complete Linux desktop. Pick a desktop environment "
    "or window manager, choose a style, enable hardware acceleration, add a Linux "
    "container for more apps, and you are ready to go. It is free and open source "
    "under the GPL-3.0 license."
)
CREDIT = (
    "SM-OS is a modified version of termux-desktop by sabamdarif (GPL-3.0). "
    "Thanks to the original author and every contributor of the open source "
    "projects this work stands on."
)

# ----------------------------------------------------------------------------
# Settings (stored in ~/.config/sm-os/tour.json)
# ----------------------------------------------------------------------------
PREFIX = os.environ.get("PREFIX", "/data/data/com.termux/files/usr")
HOME = os.path.expanduser("~")
CONF_DIR = os.path.join(os.environ.get("XDG_CONFIG_HOME", os.path.join(HOME, ".config")), "sm-os")
CONF_FILE = os.path.join(CONF_DIR, "tour.json")
AUTOSTART_DIR = os.path.join(os.environ.get("XDG_CONFIG_HOME", os.path.join(HOME, ".config")), "autostart")
AUTOSTART_FILE = os.path.join(AUTOSTART_DIR, "sm-tour.desktop")
LOCK_FILE = os.path.join(CONF_DIR, "tour.lock")


def load_settings():
    data = {"show_at_startup": True}
    try:
        with open(CONF_FILE, encoding="utf-8") as f:
            loaded = json.load(f)
        if isinstance(loaded, dict) and isinstance(loaded.get("show_at_startup"), bool):
            data["show_at_startup"] = loaded["show_at_startup"]
    except (OSError, ValueError):
        pass
    return data


def save_settings(data):
    try:
        os.makedirs(CONF_DIR, exist_ok=True)
        tmp = CONF_FILE + ".tmp"
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp, CONF_FILE)
        return True
    except OSError:
        return False


def autostart_entry_text():
    exe = os.path.join(PREFIX, "bin", "sm-tour")
    return (
        "[Desktop Entry]\n"
        "Type=Application\n"
        "Name=SM Tour\n"
        "Comment=Welcome screen and user guide for SM-OS\n"
        "Exec=%s --autostart\n"
        "Icon=help-browser\n"
        "Terminal=false\n"
        "X-GNOME-Autostart-enabled=true\n" % exe
    )


def ensure_autostart():
    """Make sure the autostart entry exists (the on/off switch lives in tour.json)."""
    try:
        os.makedirs(AUTOSTART_DIR, exist_ok=True)
        if not os.path.exists(AUTOSTART_FILE):
            with open(AUTOSTART_FILE, "w", encoding="utf-8") as f:
                f.write(autostart_entry_text())
        return True
    except OSError:
        return False


# ----------------------------------------------------------------------------
# Small helpers
# ----------------------------------------------------------------------------
def spawn(cmd):
    try:
        subprocess.Popen(
            cmd,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
        return True
    except OSError:
        return False


def open_url(url):
    for tool in ("xdg-open", "termux-open-url", "firefox", "chromium"):
        if shutil.which(tool) and spawn([tool, url]):
            return True
    return False


def launch_first(candidates):
    for name in candidates:
        if shutil.which(name) and spawn([name]):
            return True
    return False


def copy_text(text):
    Gtk.Clipboard.get(Gdk.SELECTION_CLIPBOARD).set_text(text, -1)


def esc(text):
    return GLib.markup_escape_text(text)


CSS = b"""
window.smtour { background-color: #0b1020; color: #e2e8f0; }
.smtour label { color: #e2e8f0; }
.smtour .dim { color: #94a3b8; }
.smtour .h1 { font-size: 26px; font-weight: 800; color: #ffffff; }
.smtour .h2 { font-size: 16px; font-weight: 700; color: #67e8f9; }
.smtour .lead { font-size: 15px; color: #cbd5e1; }
.smtour .brand { font-size: 44px; font-weight: 800; color: #22d3ee; }
.smtour .mono { font-family: monospace; color: #a5f3fc; }
.smtour .toast { color: #86efac; font-weight: 700; }
.smtour scrolledwindow, .smtour viewport, .smtour stack { background-color: transparent; }
.smtour stacksidebar { background-color: #0f1530; border-right: 1px solid #1e2547; }
.smtour stacksidebar row { padding: 11px 16px; color: #cbd5e1; }
.smtour stacksidebar row:selected { background-image: none; background-color: rgba(34,211,238,0.16); color: #ffffff; }
.smtour .card { background-color: #121a3a; border: 1px solid #222c5a; border-radius: 12px; padding: 14px 16px; }
.smtour .cmdrow { background-color: #0d1330; border: 1px solid #1d2650; border-radius: 8px; padding: 6px 10px; }
.smtour .bottombar { background-color: #0f1530; border-top: 1px solid #1e2547; padding: 10px 16px; }
.smtour button { background-image: none; background-color: #1b2552; color: #e2e8f0; border: 1px solid #2b3877; border-radius: 8px; padding: 6px 14px; box-shadow: none; text-shadow: none; }
.smtour button:hover { background-color: #26336f; }
.smtour button.accent { background-color: #22d3ee; color: #06121f; border-color: #22d3ee; font-weight: 700; }
.smtour button.accent:hover { background-color: #67e8f9; }
.smtour button.accent label { color: #06121f; }
.smtour .avatar { background-image: linear-gradient(to bottom right, #22d3ee, #a78bfa); border-radius: 56px; min-width: 112px; min-height: 112px; }
.smtour .avatar label { color: #0b1020; font-size: 40px; font-weight: 800; }
.smtour switch { background-color: #26336f; border-radius: 14px; }
.smtour switch:checked { background-color: #22d3ee; }
"""


def add_class(widget, *names):
    ctx = widget.get_style_context()
    for n in names:
        ctx.add_class(n)
    return widget


# ----------------------------------------------------------------------------
# Page building blocks
# ----------------------------------------------------------------------------
def label(text, *classes, markup=False, xalign=0.0):
    lbl = Gtk.Label()
    if markup:
        lbl.set_markup(text)
    else:
        lbl.set_text(text)
    lbl.set_xalign(xalign)
    lbl.set_line_wrap(True)
    lbl.set_line_wrap_mode(Pango.WrapMode.WORD_CHAR)
    lbl.set_max_width_chars(80)
    add_class(lbl, *classes)
    return lbl


def page_box():
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14)
    box.set_margin_top(24)
    box.set_margin_bottom(24)
    box.set_margin_start(28)
    box.set_margin_end(28)
    return box


def card(title, body_text=None, children=()):
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    add_class(box, "card")
    if title:
        box.pack_start(label(title, "h2"), False, False, 0)
    if body_text:
        box.pack_start(label(body_text), False, False, 0)
    for child in children:
        box.pack_start(child, False, False, 0)
    return box


def bullet_list(items):
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4)
    for text in items:
        box.pack_start(label("•  " + text), False, False, 0)
    return box


class TourWindow(Gtk.Window):
    def __init__(self, settings):
        Gtk.Window.__init__(self, title=APP_NAME)
        self.settings = settings
        self.switches = []
        self.toast_id = None
        self.toast = Gtk.Label()
        add_class(self.toast, "toast")
        add_class(self, "smtour")
        self.set_default_size(940, 600)
        self.set_position(Gtk.WindowPosition.CENTER)
        self.connect("destroy", Gtk.main_quit)
        self.connect("key-press-event", self.on_key)

        provider = Gtk.CssProvider()
        try:
            provider.load_from_data(CSS)
            Gtk.StyleContext.add_provider_for_screen(
                Gdk.Screen.get_default(), provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
            )
        except GLib.Error as err:  # a CSS problem must never stop the window from opening
            print("SM Tour: styling skipped (%s)" % err.message, file=sys.stderr)

        root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.add(root)

        self.stack = Gtk.Stack()
        self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.stack.set_transition_duration(160)
        sidebar = Gtk.StackSidebar()
        sidebar.set_stack(self.stack)
        sidebar.set_size_request(210, -1)

        body = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL)
        body.pack_start(sidebar, False, False, 0)
        body.pack_start(self.stack, True, True, 0)
        root.pack_start(body, True, True, 0)

        self.pages = [
            ("welcome", "Welcome", self.page_welcome),
            ("features", "Features", self.page_features),
            ("desktop", "Desktop & Styles", self.page_desktop),
            ("manual", "User Manual", self.page_manual),
            ("hardware", "Graphics & Apps", self.page_hardware),
            ("help", "Tips & Fixes", self.page_help),
            ("settings", "Settings", self.page_settings),
            ("about", "About Developer", self.page_about),
        ]
        for name, title, builder in self.pages:
            scroller = Gtk.ScrolledWindow()
            scroller.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.AUTOMATIC)
            scroller.add(builder())
            self.stack.add_titled(scroller, name, title)
        self.stack.connect("notify::visible-child-name", self.on_page_changed)

        root.pack_start(self.build_bottom_bar(), False, False, 0)
        self.on_page_changed()

    # ---- navigation / bottom bar -------------------------------------------
    def build_bottom_bar(self):
        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        add_class(bar, "bottombar")

        switch = self.make_startup_switch()
        bar.pack_start(switch, False, False, 0)
        bar.pack_start(label("Show this window at startup"), False, False, 0)
        bar.pack_start(self.toast, False, False, 6)

        self.btn_close = Gtk.Button(label="Close")
        self.btn_close.connect("clicked", lambda *_: self.destroy())
        self.btn_next = Gtk.Button(label="Next  ▶")
        add_class(self.btn_next, "accent")
        self.btn_next.connect("clicked", self.go_next)
        self.btn_back = Gtk.Button(label="◀  Back")
        self.btn_back.connect("clicked", self.go_back)

        bar.pack_end(self.btn_next, False, False, 0)
        bar.pack_end(self.btn_back, False, False, 0)
        bar.pack_end(self.btn_close, False, False, 6)
        return bar

    def page_index(self):
        current = self.stack.get_visible_child_name()
        for i, (name, _t, _b) in enumerate(self.pages):
            if name == current:
                return i
        return 0

    def on_page_changed(self, *_args):
        i = self.page_index()
        self.btn_back.set_sensitive(i > 0)
        last = i == len(self.pages) - 1
        self.btn_next.set_label("Finish" if last else "Next  ▶")

    def go_next(self, *_args):
        i = self.page_index()
        if i >= len(self.pages) - 1:
            self.destroy()
        else:
            self.stack.set_visible_child_name(self.pages[i + 1][0])

    def go_back(self, *_args):
        i = self.page_index()
        if i > 0:
            self.stack.set_visible_child_name(self.pages[i - 1][0])

    def on_key(self, _widget, event):
        if event.keyval == Gdk.KEY_Escape:
            self.destroy()
            return True
        return False

    # ---- startup switch (bottom bar + settings page stay in sync) ----------
    def make_startup_switch(self):
        sw = Gtk.Switch()
        sw.set_active(self.settings["show_at_startup"])
        sw.set_valign(Gtk.Align.CENTER)
        sw.connect("notify::active", self.on_switch)
        self.switches.append(sw)
        return sw

    def on_switch(self, widget, _param):
        value = widget.get_active()
        if value == self.settings["show_at_startup"]:
            return
        self.settings["show_at_startup"] = value
        ok = save_settings(self.settings)
        if value:
            ensure_autostart()
        for other in self.switches:
            if other.get_active() != value:
                other.set_active(value)
        if ok:
            self.show_toast("Saved: will %s at startup" % ("show" if value else "not show"))
        else:
            self.show_toast("Could not save the setting")

    def show_toast(self, text):
        self.toast.set_text(text)
        if self.toast_id:
            GLib.source_remove(self.toast_id)
        self.toast_id = GLib.timeout_add_seconds(3, self.clear_toast)

    def clear_toast(self):
        self.toast.set_text("")
        self.toast_id = None
        return False

    # ---- reusable widgets that need the window -----------------------------
    def cmd_row(self, command, description):
        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        add_class(row, "cmdrow")
        text = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=2)
        text.pack_start(label(command, "mono"), False, False, 0)
        text.pack_start(label(description, "dim"), False, False, 0)
        row.pack_start(text, True, True, 0)
        btn = Gtk.Button(label="Copy")
        btn.set_valign(Gtk.Align.CENTER)
        btn.connect("clicked", lambda *_: (copy_text(command), self.show_toast("Copied: " + command)))
        row.pack_start(btn, False, False, 0)
        return row

    def link_button(self, text, url, accent=False):
        btn = Gtk.Button(label=text)
        if accent:
            add_class(btn, "accent")

        def clicked(*_):
            if not open_url(url):
                copy_text(url)
                self.show_toast("No browser found. Link copied: " + url)

        btn.connect("clicked", clicked)
        return btn

    def action_button(self, text, candidates):
        btn = Gtk.Button(label=text)

        def clicked(*_):
            if not launch_first(candidates):
                self.show_toast("%s is not installed" % text)

        btn.connect("clicked", clicked)
        return btn

    # ---- pages --------------------------------------------------------------
    def page_welcome(self):
        box = page_box()
        box.pack_start(label("Welcome to", "dim"), False, False, 0)
        box.pack_start(label(OS_NAME, "brand"), False, False, 0)
        box.pack_start(
            label(
                "A full Linux desktop, running inside your phone. This quick tour shows "
                "what you can do and how to get the most out of it. Use Next to walk "
                "through every page, or pick a topic on the left.",
                "lead",
            ),
            False, False, 0,
        )
        actions = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        actions.pack_start(
            self.action_button("Terminal", ["xfce4-terminal", "qterminal", "lxterminal", "x-terminal-emulator", "xterm"]),
            False, False, 0,
        )
        actions.pack_start(
            self.action_button("File Manager", ["thunar", "pcmanfm-qt", "pcmanfm", "caja", "nemo", "dolphin"]),
            False, False, 0,
        )
        actions.pack_start(self.action_button("Add To Menu", ["add2menu"]), False, False, 0)
        box.pack_start(card("Quick actions", "Open your most used tools right away.", [actions]), False, False, 0)
        box.pack_start(
            card(
                "Tip",
                "You can always bring this window back from the application menu "
                "(search for \"SM Tour\") or by typing  sm-tour  in a terminal. "
                "Use the switch at the bottom to choose whether it opens at startup.",
            ),
            False, False, 0,
        )
        return box

    def page_features(self):
        box = page_box()
        box.pack_start(label("What you get", "h1"), False, False, 0)
        feats = [
            ("Easy setup", "One command installs everything. Guided questions, sensible defaults."),
            ("Many desktops", "Xfce, LXQt, MATE, GNOME, Cinnamon, KDE Plasma, plus window managers like Openbox, i3, dwm, bspwm, Awesome, Fluxbox, IceWM and WMaker."),
            ("Beautiful styles", "Pick a ready-made look (theme, icons, wallpapers, fonts) and change it any time."),
            ("Hardware acceleration", "Installs the GPU drivers needed for smoother graphics where your device supports it."),
            ("Two ways to connect", "Termux:X11 for best performance, or VNC if you prefer a viewer app."),
            ("Linux containers", "Run a proot or chroot distro (Debian, Ubuntu, Arch, Fedora) to install far more apps."),
            ("App store", "Install popular apps from a simple app store."),
            ("Camera support", "vSouchi exposes Android cameras as /dev/video0 on aarch64 devices."),
        ]
        for title, text in feats:
            box.pack_start(card(title, text), False, False, 0)
        return box

    def page_desktop(self):
        box = page_box()
        box.pack_start(label("Desktop & Styles", "h1"), False, False, 0)
        box.pack_start(
            label("SM-OS supports full desktop environments and lightweight window managers. "
                  "You can switch between them or change the look without reinstalling everything.", "lead"),
            False, False, 0,
        )
        box.pack_start(card("Desktop environments", None, [bullet_list(["Xfce", "LXQt", "MATE", "GNOME", "Cinnamon", "KDE Plasma"])]), False, False, 0)
        box.pack_start(card("Window managers", None, [bullet_list(["Openbox", "i3", "dwm", "bspwm", "Awesome", "Fluxbox", "IceWM", "WMaker"])]), False, False, 0)
        box.pack_start(self.cmd_row("setup-sm-os --change style", "Change the look (theme, icons, wallpaper) of your desktop"), False, False, 0)
        box.pack_start(self.cmd_row("setup-sm-os --change de", "Switch to another desktop environment or window manager"), False, False, 0)
        box.pack_start(self.cmd_row("setup-sm-os --reinstall icons,themes,config", "Reinstall icons, themes and config if something looks broken"), False, False, 0)
        links = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        links.pack_start(self.link_button("Xfce styles", DOCS_URL + "xfce_styles.md"), False, False, 0)
        links.pack_start(self.link_button("Openbox styles", DOCS_URL + "openbox_styles.md"), False, False, 0)
        links.pack_start(self.link_button("Keybindings cheat sheet", DOCS_URL + "see-more.md"), False, False, 0)
        box.pack_start(links, False, False, 0)
        return box

    def page_manual(self):
        box = page_box()
        box.pack_start(label("User Manual", "h1"), False, False, 0)
        box.pack_start(label("Run these in a Termux terminal. Press Copy to copy a command.", "dim"), False, False, 0)

        box.pack_start(label("Start and stop the desktop", "h2"), False, False, 0)
        for cmd, desc in [
            ("tx11start", "Start the desktop with Termux:X11 and GPU acceleration"),
            ("tx11start --nogpu --legacy", "Start without GPU acceleration, if you see a black screen or crashes"),
            ("tx11start --xstartup cinnamon-session", "Start a different desktop than the one you installed"),
            ("tx11stop", "Stop Termux:X11 (add -f to force)"),
            ("vncstart", "Start the VNC server (add --nogpu to disable the GPU)"),
            ("vncstop", "Stop the VNC server (add -f to force)"),
            ("gui --start", "Start the desktop with the mode you chose"),
            ("gui --stop", "Stop the desktop"),
            ("gui --kill", "Stop every GUI session"),
        ]:
            box.pack_start(self.cmd_row(cmd, desc), False, False, 0)

        box.pack_start(label("Manage SM-OS", "h2"), False, False, 0)
        for cmd, desc in [
            ("setup-sm-os --change hw", "Change the hardware acceleration method"),
            ("setup-sm-os --change pd", "Change the installed Linux container"),
            ("setup-sm-os --change autostart", "Change what starts automatically"),
            ("setup-sm-os --change display", "Change the Termux:X11 display number"),
            ("setup-sm-os --reset", "Undo changes made by SM-OS without removing packages"),
            ("setup-sm-os --remove", "Uninstall SM-OS"),
            ("setup-sm-os --debug --install", "Install while writing a log file (~/sm-os.log)"),
        ]:
            box.pack_start(self.cmd_row(cmd, desc), False, False, 0)

        box.pack_start(label("Handy tools", "h2"), False, False, 0)
        for cmd, desc in [
            ("add2menu", "Add an app from your Linux container to the desktop menu"),
            ("tdconfig", "Print your current SM-OS configuration"),
            ("termux-color", "Switch terminal color schemes with a live preview"),
            ("termux-nf", "Install a Nerd Font in Termux"),
            ("startssh", "Start an SSH server (stopssh stops it)"),
            ("extract <file>", "Extract any archive"),
            ("myip", "Show your IP address"),
            ("sm-tour", "Open this tour again"),
        ]:
            box.pack_start(self.cmd_row(cmd, desc), False, False, 0)
        return box

    def page_hardware(self):
        box = page_box()
        box.pack_start(label("Graphics & Apps", "h1"), False, False, 0)
        box.pack_start(card(
            "Hardware acceleration",
            "SM-OS can install GPU drivers for Adreno (Qualcomm) and Mali devices so the "
            "desktop and apps feel smoother. If the screen turns black or apps crash, start "
            "with  tx11start --nogpu --legacy  or change the method with  setup-sm-os --change hw.",
        ), False, False, 0)
        box.pack_start(card(
            "Linux containers",
            "A container (Debian, Ubuntu, Arch or Fedora) lets you install many more apps than "
            "Termux normally offers. Use the command named after your distro, for example:",
            [
                self.cmd_row("debian install firefox", "Install a package in the container and add it to the menu"),
                self.cmd_row("debian remove firefox", "Remove it and delete its menu entry"),
            ],
        ), False, False, 0)
        box.pack_start(card(
            "Camera & Windows apps",
            "vSouchi gives you a webcam on supported phones. Wine (or Mobox) can run some Windows apps. "
            "Both are optional and explained in the docs.",
        ), False, False, 0)
        links = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        links.pack_start(self.link_button("Hardware acceleration guide", DOCS_URL + "hw-acceleration.md"), False, False, 0)
        links.pack_start(self.link_button("Containers guide", DOCS_URL + "proot-container.md"), False, False, 0)
        links.pack_start(self.link_button("Wine", DOCS_URL + "wine.md"), False, False, 0)
        box.pack_start(links, False, False, 0)
        return box

    def page_help(self):
        box = page_box()
        box.pack_start(label("Tips & Fixes", "h1"), False, False, 0)
        tips = [
            ("Black screen or crash", "Try  tx11start --nogpu --legacy.  If that works, change the acceleration method with  setup-sm-os --change hw."),
            ("Desktop closes by itself on Android 12+", "Android may kill background processes. Disable the Phantom Process Killer (see the guide link below)."),
            ("Use the right Termux", "Install Termux from GitHub or F-Droid. The Google Play version does not work."),
            ("Something looks wrong after a change", "Run  setup-sm-os --reinstall icons,themes,config  to restore the look."),
            ("Need a log for a bug report", "Run  tx11start --debug  or  setup-sm-os --debug --install.  The installer writes ~/sm-os.log."),
            ("Keep your phone awake", "Keep Termux in the notification area and allow it to run without battery limits."),
        ]
        for title, text in tips:
            box.pack_start(card(title, text), False, False, 0)
        links = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        links.pack_start(self.link_button("Disable Phantom Process Killer", DOCS_URL + "disable-phantom-process-killing.md"), False, False, 0)
        links.pack_start(self.link_button("Report a problem", ISSUES_URL), False, False, 0)
        box.pack_start(links, False, False, 0)
        return box

    def page_settings(self):
        box = page_box()
        box.pack_start(label("Settings", "h1"), False, False, 0)

        row = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        row.pack_start(self.make_startup_switch(), False, False, 0)
        row.pack_start(label("Show SM Tour when the desktop starts"), False, False, 0)
        box.pack_start(card(
            "Startup",
            "Switch this off if you don't want the window to appear every time. "
            "You can switch it on again here at any time, or from the bar at the bottom.",
            [row],
        ), False, False, 0)

        status = "present" if os.path.exists(AUTOSTART_FILE) else "missing (it is created when you switch startup on)"
        box.pack_start(card(
            "Files",
            "Settings file:  %s\nAutostart entry:  %s  (%s)" % (CONF_FILE, AUTOSTART_FILE, status),
        ), False, False, 0)
        return box

    def page_about(self):
        box = page_box()
        box.pack_start(label("About Developer", "h1"), False, False, 0)

        head = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=20)
        avatar = Gtk.Box()
        add_class(avatar, "avatar")
        avatar.set_valign(Gtk.Align.START)
        initials = Gtk.Label(label="SM")
        initials.set_halign(Gtk.Align.CENTER)
        initials.set_valign(Gtk.Align.CENTER)
        avatar.pack_start(initials, True, True, 0)
        head.pack_start(avatar, False, False, 0)

        who = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        who.pack_start(label(DEV_NAME, "h1"), False, False, 0)
        who.pack_start(label("%s  ·  %s" % (DEV_ROLE, DEV_HANDLE), "h2"), False, False, 0)
        who.pack_start(label(DEV_BIO, "lead"), False, False, 0)
        head.pack_start(who, True, True, 0)
        box.pack_start(head, False, False, 0)

        links = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        links.pack_start(self.link_button("Telegram  " + DEV_HANDLE, DEV_TELEGRAM, accent=True), False, False, 0)
        links.pack_start(self.link_button("GitHub", DEV_GITHUB), False, False, 0)
        links.pack_start(self.link_button("SM-OS repository", REPO_URL), False, False, 0)
        links.pack_start(self.link_button("Report a problem", ISSUES_URL), False, False, 0)
        box.pack_start(links, False, False, 0)

        box.pack_start(card("About %s" % OS_NAME, OS_ABOUT), False, False, 0)
        box.pack_start(card("Credits & license", CREDIT, [self.link_button("Original termux-desktop project", UPSTREAM_URL)]), False, False, 0)
        box.pack_start(label("%s %s  ·  GPL-3.0  ·  © 2026 %s" % (APP_NAME, APP_VERSION, DEV_NAME), "dim"), False, False, 0)
        return box


def single_instance():
    """Return an open lock handle, or None if another SM Tour is already running."""
    try:
        os.makedirs(CONF_DIR, exist_ok=True)
        handle = open(LOCK_FILE, "w")
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return handle
    except BlockingIOError:
        return None
    except OSError:
        return open(os.devnull, "w")


def main():
    settings = load_settings()
    autostart = "--autostart" in sys.argv[1:]
    if "--help" in sys.argv[1:] or "-h" in sys.argv[1:]:
        print("Usage: sm-tour [--autostart]\n  --autostart   open only if 'Show at startup' is on")
        return 0
    if autostart:
        if not settings["show_at_startup"]:
            return 0
        time.sleep(3)  # let the panel and desktop finish loading first
    lock = single_instance()
    if lock is None:
        return 0
    if Gdk.Screen.get_default() is None:
        print("SM Tour needs a graphical desktop. Start the desktop first (tx11start).", file=sys.stderr)
        return 1
    GLib.set_prgname("sm-tour")
    GLib.set_application_name(APP_NAME)
    win = TourWindow(settings)
    win.show_all()
    Gtk.main()
    return 0


if __name__ == "__main__":
    sys.exit(main())
