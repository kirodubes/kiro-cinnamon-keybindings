#!/usr/bin/env python3
"""Add Kiro keys that are new since the last login to a user's own Cinnamon key list and key sheet."""
# Cinnamon copies the whole custom-list into the user's dconf the first time a shortcut is changed in Keyboard
# settings; from then on that copy hides every key the package adds later. ~/.config/cinnamon/keybindings.txt
# comes from skel and goes stale the same way. Runs at each Cinnamon login from /etc/xdg/autostart.
import ast
import re
import subprocess
from pathlib import Path

SHARE = Path("/usr/share/kiro-cinnamon-keybindings")
LIST_KEY = "/org/cinnamon/desktop/keybindings/custom-list"
STATE = Path.home() / ".local/state/kiro-cinnamon-keybindings/seen"
SHEET = Path.home() / ".config/cinnamon/keybindings.txt"


def _kiro_keys():
    """(id, sheet line) pairs in package order, from keys.list."""
    pairs = []
    for row in (SHARE / "keys.list").read_text(encoding="utf-8").splitlines():
        if "\t" in row:
            kid, line = row.split("\t", 1)
            pairs.append((kid, line))
    return pairs


def _number(kid):
    m = re.fullmatch(r"custom-kiro-(\d+)", kid)
    return int(m.group(1)) if m else 0


def _add_to_sheet(lines):
    """Put the sheet lines that are missing into section 1 of the user's key sheet."""
    if not SHEET.exists():
        return
    text = SHEET.read_text(encoding="utf-8").splitlines()
    present = {t.strip() for t in text}
    new = [ln for ln in lines if ln.strip() not in present]
    if not new:
        return
    # section 1 ends with a blank line right before the "── 2." header
    at = next((i for i, t in enumerate(text) if t.startswith("── 2.")), len(text))
    if at > 0 and not text[at - 1].strip():
        at -= 1
    text[at:at] = new
    SHEET.write_text("\n".join(text) + "\n", encoding="utf-8")


def main():
    """Merge new Kiro keys into the user's list and sheet, remembering which keys were already offered."""
    keys = _kiro_keys()
    out = subprocess.run(["dconf", "read", LIST_KEY], capture_output=True, text=True, check=False).stdout.strip()
    current = ast.literal_eval(out) if out else []
    first_run = not STATE.exists()
    if first_run:
        # keys up to the highest Kiro number the user has were offered before; a missing one was removed on purpose
        top = max((_number(k) for k in current), default=0)
        seen = set(current) | {k for k, _ in keys if _number(k) <= top}
    else:
        seen = set(STATE.read_text(encoding="utf-8").split())
    added = [k for k, _ in keys if k not in seen and k not in current]
    if added:
        subprocess.run(["dconf", "write", LIST_KEY, str(current + added)], check=True)
    sheet_ids = set(added) | (set(current) if first_run else set())
    _add_to_sheet([line for k, line in keys if k in sheet_ids])
    STATE.parent.mkdir(parents=True, exist_ok=True)
    STATE.write_text("\n".join(sorted(seen | {k for k, _ in keys})) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
