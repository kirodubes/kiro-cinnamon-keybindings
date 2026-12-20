# CLAUDE.md — kiro-cinnamon-keybindings

The Kiro keys for Cinnamon (X11 `cinnamon`, Wayland `cinnamon-wayland`; XDG_CURRENT_DESKTOP=X-Cinnamon). User-facing
description: [README.md](./README.md). Sibling of kiro-budgie-, kiro-mate- and kiro-plasma-keybindings.

## How it works
- `org.cinnamon.desktop.keybindings custom-list` (names) + `/org/cinnamon/desktop/keybindings/custom-keybindings/<name>/`
  (`name`, `command`, `binding` = array). System dconf defaults in `/etc/dconf/db/local.d/50-kiro-cinnamon-keybindings`.

## Do not change
- **Edit `generate-keys.py`, never the generated files**; then `ruff check generate-keys.py`.
- **Only keys Cinnamon leaves free.** ctrl + alt + End is Cinnamon's **shut down**: never bind it. super + e (home),
  ctrl + alt + l (lock), super + l/s/d/p/o/space, super + arrows are Cinnamon's too.
- **New keys go at the end of `KEYS`**: a shortcut's dconf name (custom-kiro-<N>) is its place in the list and a
  user's own change is stored under it; inserting earlier moves those changes onto other shortcuts.
- Only call apps the Cinnamon editions ship: Thunar is XFCE-only (the file-manager keys called it until 2026-12-20).
- No AZERTY helper needed (tested): unlike MATE, Cinnamon's key map is right before it grabs.

## Build
Recipe `~/KIRO-PKG-BUILD-APPS/kiro-cinnamon-keybindings`, flow `flow-kiro-cinnamon-keybindings`, nemesis_repo.
Erik runs it.
