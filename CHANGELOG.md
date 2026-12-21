# Changelog

All notable changes to **kiro-cinnamon-keybindings** are documented here. Dates are `YYYY.MM.DD`, newest first.

## 2026.12.21

### What Changed
- **New keys now reach users who changed a shortcut.** Super+Ctrl+Shift+G (Gaming Tweak Tool) and ctrl + alt + h did
  nothing on riker (Cinnamon): once a user changes one shortcut in Keyboard settings, Cinnamon keeps its own copy of
  the key list, and that copy hides every key added later. The keybindings overview (Super+Ctrl+S) did not list them
  either, because it reads the user's `~/.config/cinnamon/keybindings.txt`, copied from skel before those keys existed.
  A login script now adds keys that are new since the last login to both. A Kiro key the user removed stays removed.

### Technical Details
- `kiro-new-keys.py`, started by `/etc/xdg/autostart/kiro-cinnamon-new-keys.desktop` (`OnlyShowIn=X-Cinnamon`):
  reads the user's `custom-list`, appends the Kiro ids it has not offered before, writes the ids it has offered to
  `~/.local/state/kiro-cinnamon-keybindings/seen`. First run: every id up to the highest `custom-kiro-<N>` in the
  user's list counts as offered (a gap there is a key the user removed), and the sheet gets the lines of every key in
  the list that it lacks. Each sheet line goes at the end of its own section (`keys.list` carries the section);
  the first version always used section 1. The same script now ships in the Budgie, GNOME and MATE packages.
- `generate-keys.py` also writes `usr/share/kiro-cinnamon-keybindings/keys.list` (id, section header, sheet line).
- Tested on riker: a list ending at custom-kiro-66 + a user key gets 67 and 68 and both sheet lines; a second run
  changes nothing; a removed custom-kiro-68 is not added back.

### Files Modified
- `generate-keys.py`, `README.md`, `CLAUDE.md`, `CHANGELOG.md`
- New: `usr/share/kiro-cinnamon-keybindings/kiro-new-keys.py`, `usr/share/kiro-cinnamon-keybindings/keys.list`,
  `etc/xdg/autostart/kiro-cinnamon-new-keys.desktop`

## 2026.12.20

### What Changed
- **Super+Ctrl+Shift+G opens Gaming Tweak Tool**, the same key as on every other Kiro desktop (custom-kiro-68, added at the end so user changes keep their numbers).
- **ctrl + alt + h: KiroTux Cinnamon Premium** (Erik, as on XFCE): the app when it is installed, otherwise an offline
  page about it (`kiro-cinnamon-premium-key`, shipped by kiro-cinnamon). Added at the end of `KEYS`.
- **Four keys from the XFCE edition** (Erik): `super + h` btop, `super + w` the default web browser,
  `super + shift + d` dmenu, `ctrl + alt + n` Cinnamon's settings.
- **The file-manager keys open Nemo** (`super + shift + Return`, `super + shift + f`, `super + F8`,
  `super + shift + KP_Enter`). They started Thunar, which is only in the XFCE edition, so on Cinnamon they did nothing.

### Technical Details
- The new keys are appended at the end of `KEYS` (custom-kiro-63..66): a shortcut's number is its place in the list
  and a user's own change is stored under that number, so inserting earlier would move those changes.
- The browser key runs `sh -c "gtk-launch $(xdg-settings get default-web-browser)"`: XFCE's `exo-open` isn't on
  Cinnamon. dmenu needs the `dmenu` package (on the KiroTux Cinnamon ISO since today).
- Checked with `dconf compile` on the generated `local.d` file.

### Files Modified
- `generate-keys.py`, `etc/dconf/db/local.d/50-kiro-cinnamon-keybindings`, both `keybindings.txt`

## 2026.12.09

### What Changed
- **alt + f / alt + t: favourite / trash wallpaper**, as on ohmychadwm (Erik). Before, alt + f and alt + t were
  left unbound for app File/Tools menus. That was Claude's own call, never Erik's, and ohmychadwm and XFCE bind both.
- **The rest of ohmychadwm's keys where the desktop leaves them free** (Erik): super + KP_Enter terminal, super +
  shift + KP_Enter file manager, F12 terminal, ctrl + alt + q / w / comma (second keys for Alacritty Tweak Tool,
  Fastfetch Tweak Tool, Mintstick), ctrl + alt + k logout menu, super + ctrl + Print flameshot, alt + Left / Right
  previous / next wallpaper, alt + Up / Down pause / resume Variety, super + ctrl + space Variety selector, super +
  shift + Escape xkill, super + v pavucontrol. Left out because the desktop uses them: ctrl + Print and ctrl + shift +
  Print (Cinnamon's screenshot-to-clipboard keys).
  Not taken over: the pywal (alt + shift) keys and kiro-powermenu (Erik). Checked against the desktop's own schemas
  (Arch package defaults).

### Technical Details
- Two rows added to `generate-keys.py` after alt + n / alt + p; dconf file and both keybindings.txt regenerated.

### Files Modified
- generate-keys.py, etc/dconf/db/local.d/50-kiro-cinnamon-keybindings, both keybindings.txt copies

## 2026.12.06

### What Changed
- **alt + n / alt + p: next / previous wallpaper**, as on ohmychadwm, next to super + alt + n/p (Erik). alt + f and
  alt + t stay free: they open the File and Tools menus in apps.
- **super + q and super + shift + q close the window** (as on the Kiro tiling window managers); alt + F4 stays.
- Initial package: the Kiro keys for Cinnamon (X11 and Wayland). 43 custom shortcuts from the ohmychadwm master set
  where Cinnamon leaves the key free: terminal, file manager, browsers, editors, tweak tools, OBS, pavucontrol,
  wallpaper keys, lock, logout menu, key sheet. Left to Cinnamon: super + e (home folder; the editor keeps
  super + shift + n and super + F2), ctrl + alt + End (shut down; no btop key here) and ctrl + alt + l (lock).

### Technical Details
- Close: `org/cinnamon/desktop/keybindings/wm close` = alt + F4, super + q, super + shift + q. ctrl + alt + t opens
  alacritty through Cinnamon's default terminal, set by kiro-cinnamon. Tested on a Belgian-layout box.
- Cinnamon custom shortcuts: `custom-list` (names) in `org.cinnamon.desktop.keybindings` plus relocatable
  `custom-keybindings/<name>/` folders with `name`, `command` and `binding` (an array). Shipped as system dconf
  defaults in `/etc/dconf/db/local.d/`; a user's own change wins. IDs `custom-kiro-NN`.
- Lock runs `cinnamon-screensaver-command --lock`, as Cinnamon's own lock key.
- Checked on a Belgian-layout test machine, X11 and Wayland: the AZERTY `a` key (super + ctrl + a) works without
  help; Cinnamon sets the key map before it grabs (unlike MATE).

### Files Modified
- `etc/dconf/db/local.d/50-kiro-cinnamon-keybindings`, `etc/skel/.config/cinnamon/keybindings.txt`,
  `usr/share/kiro-cinnamon-keybindings/keybindings.txt`, `generate-keys.py`, README.md, CLAUDE.md, scaffold
