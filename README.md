# kiro-cinnamon-keybindings

The Kiro keyboard shortcuts for the **Cinnamon** desktop (X11 and Wayland): the same keys the Kiro tiling window
managers use (ohmychadwm is the master), added where Cinnamon leaves them free.

## What it ships

| Path | What |
|---|---|
| `/etc/dconf/db/local.d/50-kiro-cinnamon-keybindings` | 68 Cinnamon custom shortcuts as system defaults, plus super + q / super + shift + q to close a window |
| `/etc/skel/.config/cinnamon/keybindings.txt` | the key sheet for new users |
| `/usr/share/kiro-cinnamon-keybindings/keybindings.txt` | the same sheet, for users who already exist |
| `/etc/xdg/autostart/kiro-cinnamon-new-keys.desktop` + `/usr/share/kiro-cinnamon-keybindings/kiro-new-keys.py` | at login, adds keys that are new in an update to a user's own key list and key sheet |

Highlights: `super + Return` terminal, `super + q` close window, `super + shift + f` file manager (Nemo), `super + w` browser, `super + h` btop, `ctrl + alt + v/f/b/c/o` browsers,
`ctrl + alt + e` ArchLinux Tweak Tool, `alt + n` / `super + alt + n` next wallpaper, `super + ctrl + l` lock, `super + x` logout
menu, `super + ctrl + s` / `super + k` the key sheet. The full list is in
[keybindings.txt](usr/share/kiro-cinnamon-keybindings/keybindings.txt).

## How it works

Cinnamon reads custom shortcuts from `org.cinnamon.desktop.keybindings custom-list` and one folder per shortcut
under `/org/cinnamon/desktop/keybindings/custom-keybindings/` (System Settings > Keyboard > Shortcuts > Custom
Shortcuts). This package sets them as **system dconf defaults**, so new and existing users get the keys at their next
login, and a shortcut a user changes or removes wins.

Once a user changes one shortcut in Keyboard settings, Cinnamon keeps its own copy of the whole list, and keys added
in a later update would not show up for that user. A small script that runs at login adds those new keys to the
user's list and their `~/.config/cinnamon/keybindings.txt`. It remembers which keys it already added, so a Kiro key
you removed stays removed. Cinnamon's own keys stay as they are: super + e (home folder),
ctrl + alt + End (shut down) and ctrl + alt + l (lock) are Cinnamon's, so the Kiro keys on them are left out here.

## Install

```bash
sudo pacman -S kiro-cinnamon-keybindings
```

ArchLinux Tweak Tool installs it with the Cinnamon desktop.

## Changing the keys

Edit the list in `generate-keys.py` and run `python3 generate-keys.py` from the repo root: it writes the dconf file
both `keybindings.txt` copies and `keys.list` (for the login script), and stops on a duplicate key.

<!-- KIRO-FUNDING-FOOTER:START — managed by Kiro-HQ/cascade-readme-footer.sh -->
## Help fund Kiro

Everything I build here stays free and open — always. If Kiro or any of these
tools have ever saved you time or taught you something, a small monthly
contribution helps keep the work going. Donations target break-even, nothing
more — the core always stays free for everyone.

- GitHub Sponsors: https://github.com/sponsors/erikdubois
- Patreon: https://www.patreon.com/c/kiroproject
- YouTube memberships: https://www.youtube.com/@ErikDubois/join
- Ko-fi: https://ko-fi.com/erikdubois
- PayPal: https://www.paypal.me/erikdubois
<!-- KIRO-FUNDING-FOOTER:END -->
