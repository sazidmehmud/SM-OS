<div align="center">

<img src="assets/banner.svg" alt="SM-OS" width="780">

#### Easily install a full Linux desktop on Android, right inside Termux

![GitHub stars](https://img.shields.io/github/stars/sazidmehmud/SM-OS?style=for-the-badge&color=22d3ee) ![GitHub issues](https://img.shields.io/github/issues/sazidmehmud/SM-OS?color=a78bfa&style=for-the-badge) ![GitHub repo size](https://img.shields.io/github/repo-size/sazidmehmud/SM-OS?style=for-the-badge) ![GitHub License](https://img.shields.io/github/license/sazidmehmud/SM-OS?color=orange&style=for-the-badge)

**Made by [SM MEHMUD](https://github.com/sazidmehmud)**

> **বাংলায় সংক্ষেপে:** SM-OS দিয়ে Termux-এ এক কমান্ডে Xfce, LXQt, Openbox সহ পূর্ণ Linux ডেস্কটপ (হার্ডওয়্যার অ্যাক্সিলারেশনসহ) ইনস্টল করা যায়। ইনস্টল কমান্ড নিচে দেওয়া আছে।

</div>

---

## Key Features:

- :books: **Easy Setup:** Easy-to-follow installation process
- :desktop_computer: **Desktop Styles:** Supports Xfce, LXQt, and Openbox... others with beautiful themes
- :mechanical_arm: **Hardware Acceleration:** It will install all the drivers in order to get hardware acceleration working under termux
- :paperclips: **GUI Access:**
    - Termux:X11 (Default)
    - VNC (optional and only available if you chose `custom` during the setup)
- :package: **Package Management:**
    - APT (Termux's default and recommended)
    - [PACMAN](https://youtu.be/ditNvG5Nxj0) (pacman may be buggy, not well tested)
- :shopping: **App Store:** An appstore to install apps
- :package: **Container** It lets you use a proot/chroot distro as a container to install more apps than Termux normally supports
- :compass: **SM Tour:** A welcome window on first start with a feature tour, a user manual and an "About Developer" page. A switch at the bottom turns the startup window off, and you can switch it back on any time from inside the app
- :camera: **Camera Support:** [vSouchi](/docs/vsouchi.md) exposes Android cameras as `/dev/video0` on aarch64 devices
- And a lot more, try it

---

### Quick Navigation:

<div align="center">

**:package: [Distro Containers](/docs/proot-container.md) • :mechanical_arm: [Hardware Acceleration](/docs/hw-acceleration.md) • :wine_glass: [Wine](/docs/wine.md#wine_glasslearn-about-wine) • :bulb: [Others](/docs/see-more.md)**

</div>

---

## Getting Started:

### 1. Ensure Requirements Are Met:

> [!NOTE]
> **This Only Works On Termux From GitHub Or F-Droid.**
> **Avoid using Termux from Google Play that doesn't work due to API limitations.**

|      Component      | Requirement  |                                                                               Download                                                                                |
| :-----------------: | :----------: | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Android Version** |     8.0+     |                                                                                                                                                                       |
|     **Termux**      |    Latest    |                             [GitHub](https://github.com/termux/termux-app/releases) • [F-Droid](https://f-droid.org/packages/com.termux/)                             |
|   **Termux:X11**    |    Latest    |                                                        [GitHub](https://github.com/termux/termux-x11/releases)                                                        |
|   **Termux-API**    |    Latest    |                                                        [GitHub](https://github.com/termux/termux-api/releases)                                                        |
|     **vSouchi**     | aarch64 only |                                                   [GitHub](https://github.com/lumaparallax/vsouchi/releases/latest)                                                   |
|       **RAM**       |     3GB+     |                                                                                                                                                                       |
|     **Storage**     |    3-4GB     |
|    **Internet**     |   1.5-2GB    |                                                                                                                                                                       |
|   **VNC Viewer**    |   Optional   | [RealVNC](https://play.google.com/store/apps/details?id=com.realvnc.viewer.android) • [NetHunter Kex](https://store.nethunter.com/packages/com.offsec.nethunter.kex/) |

### 2. Currently supported Desktop Environments and Window Managers:

> [!TIP]
> Click on the Blue links to see all the available Styles for that De/Wm

| Desktop Environments         | Window Managers                    |
| ---------------------------- | ---------------------------------- |
| [Xfce](/docs/xfce_styles.md) | [Openbox](/docs/openbox_styles.md) |
| [LXQt](/docs/lxqt_styles.md) | [i3](/docs/i3wm_styles.md)         |
| MATE                         | dwm                                |
| GNOME                        | bspwm                              |
| Cinnamon                     | Awesome                            |
| KDE Plasma                   | Fluxbox                            |
|                              | IceWM                              |
|                              | WMaker                             |

### 3. Start Installation:

> [!TIP]
> **Fresh installations are recommended for best results.**

> [!IMPORTANT]
>
> ### $\textsf{\color{#d73a49}{ANDROID 12+ USERS}}$
>
> #### Disable Phantom Process Killer before installation. [Learn how](/docs/disable-phantom-process-killing.md)

#### One Liner:

```bash
bash <(curl -Lf https://raw.githubusercontent.com/sazidmehmud/SM-OS/main/setup-sm-os)
```

> [!TIP]
> You can also do a lite install which will not install all the optional packages. To do that, first run `export LITE=true` or `export LITE=1`, then run the installer

### 🎥 Video Tutorial

**Original project's installation guide (by sabamdarif):** [Watch on YouTube](https://youtu.be/SlR9f9hl5CQ)

---

### 4. Usage Instructions:

- Commands for starting and stopping Termux:X11 and VNC sessions are provided below.

## Command Reference:

### Start Termux:X11

```bash
tx11start [options]
```

Options:

- `--xstartup`: Start the user-specified xstartup.
- `--nogpu`: Disable GPU acceleration.
- `--legacy`: Enable legacy drawing.
- Combine options for specific configurations (e.g., `tx11start --nogpu --legacy`).
- `--help`: Show help.

<details>
<summary>Full Example:</summary>

- `tx11start` _to start Termux:X11 with gpu acceleration_
- `tx11start --xstartup cinnamon-session` _to start cinnamon even if you setup with xfce or anything else_
- `tx11start --nogpu` _to start Termux:X11 without gpu acceleration_
- `tx11start --nogpu --legacy` _to start Termux:X11 without gpu acceleration and *-legacy-drawing*_
- `tx11start --legacy` _to start Termux:X11 with *-legacy-drawing* (with gpu)_
- `tx11start --debug --OTHER-PARAMETERS` _To see log of that command_
    > tx11start --debug --nogpu _To see tx11start --nogpu's log_

</details>

### Stop Termux:X11

```bash
tx11stop [-f]
```

Options:

- `-f`: Force stop.
- `--help`: Show help.

### Start VNC

```bash
vncstart [options]
```

Options:

- `--nogpu`: Disable GPU acceleration.
- `--help`: Show help.

### Stop VNC

```bash
vncstop [-f]
```

Options:

- `-f`: Force stop.
- `--help`: Show help.

### GUI Commands

```bash
gui [options]
```

Options:

- `--start`: Start GUI (use `vnc` or `tx11` as arguments).
- `--display`: Launch the current desktop environment on another X11 display server over the same network.
- `--stop`: Stop GUI.
- `--kill`: Stop all GUI sessions.
- `--help`: Show help.

<details>
<summary>Full Example:</summary>

##### If you select only one of them to access gui

- `gui --start / gui -l` _to start Termux gui_
- `gui --stop / gui -s` _to stop gui_
- `gui --display / gui -d` `<IP_ADDRESS>:<DISPLAY_PORT>` _To launch the current desktop environment on another X11 display server over the same network_

##### If you select both for gui access

- `gui -l / --start` `vnc` _to start VNC_
- `gui -l / --start` `tx11` _to start Termux:X11_
- `gui -s / --stop` `vnc` _to stop VNC_
- `gui -s / --stop` `tx11` _to stop Termux:X11_
- `gui -k / --kill / -kill` _to kill both vncserver and Termux:x11 At Once_
- `gui --display / gui -d` `<IP_ADDRESS>:<DISPLAY_PORT>` _To launch the current desktop environment on another X11 display server over the same network_. For more click :- [Here](https://github.com/sazidmehmud/SM-OS/blob/main/docs/see-more.md#hammer_and_wrenchhow-to-use-x11-display-forwarding-option)

</details>

### SM Tour

```bash
sm-tour
```

- Opens the welcome window with the tour, user manual and developer page. It also lives in the application menu as **SM Tour**.
- It opens by itself when the desktop starts. Use the **Show this window at startup** switch at the bottom (or the **Settings** page) to turn that off or on again.
- Already installed SM-OS earlier? Run `setup-sm-os --tour` to add it.

### Setup Commands

```bash
setup-sm-os [options]
```

Options:

- `--change style`: Change desktop style.
- `--change hw`: Modify hardware acceleration settings.
- `--reset`: Reset all changes.
- `--remove`: Uninstall SM-OS.
- `--local-config`: Start the installation from a pre-made config file.
- `--tour`: Install or update SM Tour.
- `--help`: Show help.

<details>
<summary>Full Example:</summary>

- `setup-sm-os --change style` _To Change Desktop Style_
- `setup-sm-os --change hw` _To Change Hardware Acceleration Method_
- `setup-sm-os --change pd` _To Change Installed Proot-Distro_
- `setup-sm-os --change autostart` _To change autostart behaviour_
- `setup-sm-os --change display` _To change termux:x11 display port_
- `setup-sm-os --change de` _To switch between different desktop environment or window manager_
  <br>

- `setup-sm-os --reinstall icons / themes /config` _To Reinstall Icons / Themes / Config_
- `setup-sm-os --reinstall icons,themes,..etc` _To Reinstall Them At Once_
  <br>

- `setup-sm-os --reset` _To Reset All Changes Made By This Script Without Uninstalling The Packages_
  <br>

- `setup-sm-os --remove / -r` _To Remove SM-OS_
  <br>

- `setup-sm-os --local-config / -config` _Start the installation from a pre-made config file_ > Each time you install the desktop environment or make some changes using the script it writes all your config to the `/data/data/com.termux/files/usr/etc/sm-os/configuration.conf` file. Copy that somewhere else, so next time when you want to install the desktop environment with that old config all you have to do is `setup-sm-os --local-config /path/to/configuration.conf`
  <br>

- `setup-sm-os --debug` **(At the start)** _To generate a log file for any of the above commands_
    - `setup-sm-os --debug --install` _To create a log of whole installation process_

</details>

---

## Associated Repos:

- [Termux-AppStore](https://github.com/sabamdarif/Termux-AppStore)
  License: GPL

- [chroot-distro](https://github.com/sabamdarif/chroot-distro)
  License: GPL

> Themes, icons, wallpapers and some prebuilt packages are fetched at install time from the upstream
> [sabamdarif/termux-desktop](https://github.com/sabamdarif/termux-desktop) repository.

---

## 📜 License & Credits

SM-OS is free software, released under the **[GNU General Public License v3.0](LICENSE)**.

**SM-OS is a modified version of [termux-desktop](https://github.com/sabamdarif/termux-desktop) by [sabamdarif](https://github.com/sabamdarif)** (GPL-3.0). Huge thanks to the original author and all its contributors.

```
Copyright (C) 2024 sabamdarif          (original termux-desktop)
Copyright (C) 2026 SM MEHMUD           (SM-OS modifications: branding, command names, paths)

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
```

**Changes from upstream:** renamed to SM-OS; installer command is `setup-sm-os`; install directory is `$PREFIX/etc/sm-os`; log file is `~/sm-os.log`; new banner, README and documentation links.

---

## Acknowledgments:

Special thanks to:

- [sabamdarif/termux-desktop](https://github.com/sabamdarif/termux-desktop) (the base of this project)
- [LinuxDroidMaster/Termux-Desktops](https://github.com/LinuxDroidMaster/Termux-Desktops)
- [phoenixbyrd/Termux_XFCE](https://github.com/phoenixbyrd/Termux_XFCE)
- [Yisus7u7/termux-desktop-xfce](https://github.com/JesusChapman/termux-desktop-xfce)
- [adi1090x/termux-desktop](https://github.com/adi1090x/termux-desktop)
- [Generator/termux-motd](https://github.com/Generator/termux-motd)
- [ar37-rs/virgl-angle](https://github.com/ar37-rs/virgl-angle)
- [mayTermux/myTermux](https://github.com/mayTermux/myTermux)
- [catppuccin](https://github.com/catppuccin)
- [MastaG/mesa-turnip-ppa](https://github.com/MastaG/mesa-turnip-ppa)
- [lfdevs/mesa-for-android-container](https://github.com/lfdevs/mesa-for-android-container)
- [agnostic-apollo/Android-Docs](https://github.com/agnostic-apollo/Android-Docs)

---

**If you enjoy SM-OS, consider giving it a star!** :star2:
