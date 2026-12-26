"""Write the make.fun entry line to entry.txt (UTF-8, no trailing newline)."""

import os

ENTRY_TEXT = (
    "I'm late: my cat sat on my shoes and won't move. "
    "I shook the treat bag. Without breaking eye contact, she put one paw on my car keys."
)


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 159, f"line must be 1-159 chars, got {len(ENTRY_TEXT)}"
    assert ENTRY_TEXT.splitlines() == [ENTRY_TEXT], "entry must be one line without a line break"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
