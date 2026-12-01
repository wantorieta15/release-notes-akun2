"""Release Notes From Real Life (Akun 2) — one brutally honest changelog line.

Writes the single entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when the variable is unset).
Gate: entry.txt must be UTF-8 text of 1 to 160 characters; this line is 111.
Pure stdlib; no network, no secrets, no other files.
"""

import os

# One line, 111 characters: version + fix + known issue + bug ID, punch last.
ENTRY = (
    "v2.4.1 - Fixed: snooze pressed 5 times before 07:00. "
    "Known issue: user still blames the alarm clock. [BUG-0730]"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
