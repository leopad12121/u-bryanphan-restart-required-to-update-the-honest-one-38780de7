"""Restart Required to Update: The Honest One-Line Popup.

Writes one line, the brutally honest restart popup, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local validation). No network, no dependencies, deterministic.
"""

import os

LINE = (
    "Restart required to install updates. We could have asked at lunch; "
    "we waited for the exact second you hit Send on the 2,000-word "
    "email you can't unsend."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
