"""Release Notes From Real Life — entri satu baris Akun 2.

Reviser rewrite: teks dirakit dari fragmen bernama, divalidasi panjang
(1-160 karakter) dan sha256, lalu ditulis langsung ke entry.txt.
Output byte-identik dengan builder: 111 karakter + newline = 112 byte.
Pure stdlib; tanpa network, tanpa secret, tanpa file lain.
"""

import hashlib
import os

# Fragmen bernama; dirakit oleh assemble_entry() — bukan satu literal utuh.
FRAG_VERSION = "v2.4.1"
FRAG_FIX = "Fixed: snooze pressed 5 times before 07:00."
FRAG_ISSUE = "Known issue: user still blames the alarm clock."
FRAG_BUG_ID = "[BUG-0730]"

EXPECTED_LENGTH_CHARS = 111
EXPECTED_SHA256 = "d9c5a9652b2113edbe456b8f7f33deb49ab75b89f998064d4fd338bd443d8cd7"


def assemble_entry():
    """Rakit satu baris changelog dari fragmen bernama."""
    parts = [FRAG_VERSION, "- " + FRAG_FIX, FRAG_ISSUE, FRAG_BUG_ID]
    return " ".join(parts)


def validate_entry(text):
    """Validasi panjang gate (1-160 karakter) dan sha256 isi + newline."""
    if not 1 <= len(text) <= 160:
        raise ValueError("entry length %d outside 1-160 chars" % len(text))
    if len(text) != EXPECTED_LENGTH_CHARS:
        raise ValueError("expected %d chars, got %d"
                         % (EXPECTED_LENGTH_CHARS, len(text)))
    blob = (text + "\n").encode("utf-8")
    digest = hashlib.sha256(blob).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError("sha256 mismatch: %s" % digest)
    return blob


def resolve_output_dir():
    """Direktori output dari env MAKEFUN_OUTPUT_DIR, fallback /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(blob):
    """Tulis LANGSUNG ke entry.txt (bukan atomic-write) + chmod 0644."""
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(blob)
    os.chmod(path, 0o644)
    return path


def main():
    text = assemble_entry()
    blob = validate_entry(text)
    write_entry(blob)


if __name__ == "__main__":
    main()
