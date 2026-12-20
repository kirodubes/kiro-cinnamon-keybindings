# kiro-cinnamon-keybindings

The Kiro keyboard shortcuts for the **Cinnamon** desktop (X11 and Wayland): the same keys the Kiro tiling window
managers use (ohmychadwm is the master), added where Cinnamon leaves them free.

## What it ships

| Path | What |
|---|---|
| `/etc/dconf/db/local.d/50-kiro-cinnamon-keybindings` | 66 Cinnamon custom shortcuts as system defaults, plus super + q / super + shift + q to close a window |
| `/etc/skel/.config/cinnamon/keybindings.txt` | the key sheet for new users |
| `/usr/share/kiro-cinnamon-keybindings/keybindings.txt` | the same sheet, for users who already exist |

Highlights: `super + Return` terminal, `super + q` close window, `super + shift + f` file manager (Nemo), `super + w` browser, `super + h` btop, `ctrl + alt + v/f/b/c/o` browsers,
`ctrl + alt + e` ArchLinux Tweak Tool, `alt + n` / `super + alt + n` next wallpaper, `super + ctrl + l` lock, `super + x` logout
menu, `super + ctrl + s` / `super + k` the key sheet. The full list is in
[keybindings.txt](usr/share/kiro-cinnamon-keybindings/keybindings.txt).

## How it works

Cinnamon reads custom shortcuts from `org.cinnamon.desktop.keybindings custom-list` and one folder per shortcut
under `/org/cinnamon/desktop/keybindings/custom-keybindings/` (System Settings > Keyboard > Shortcuts > Custom
Shortcuts). This package sets them as **system dconf defaults**, so new and existing users get the keys at their next
login, and a shortcut a user changes or removes wins. Cinnamon's own keys stay as they are: super + e (home folder),
ctrl + alt + End (shut down) and ctrl + alt + l (lock) are Cinnamon's, so the Kiro keys on them are left out here.

## Install

```bash
sudo pacman -S kiro-cinnamon-keybindings
```

ArchLinux Tweak Tool installs it with the Cinnamon desktop.

## Changing the keys

Edit the list in `generate-keys.py` and run `python3 generate-keys.py` from the repo root: it writes the dconf file
and both `keybindings.txt` copies, and stops on a duplicate key.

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
