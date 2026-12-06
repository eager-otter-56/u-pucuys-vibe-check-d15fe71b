"""Vibe Check — entry writer.

Writes one line naming the vibe our own codebase gives off
to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

The line is the micro-sweep's own newsroom: every main.py files one joke
under 140 characters, and the Groq editor ranks its own jokes first.
"""

import os

ENTRY = (
    "My repo smells like a newsroom on deadline night: every main.py files "
    "one joke under 140 characters, and the editor is a Groq model that "
    "ranks its own jokes first and bills me for the applause."
)


def main():
    # Gate: 1-199 characters, a single non-blank line.
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} outside 1-199"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"
    assert len(written) == len(ENTRY)


if __name__ == "__main__":
    main()
