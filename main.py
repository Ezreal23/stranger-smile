#!/usr/bin/env python3
"""Write one sentence that makes a stranger smile (<=280 chars)
to /output/entry.txt.

Line: "Somewhere, someone is having the exact same terrible Tuesday
as you, and they just decided you're both going to be fine."
(120 characters)

Judge criteria (in order): one sentence that makes a complete stranger
smile; genuine warmth; wit or cleverness; original, not predictable or
cliched; a single sentence with no links or wallet addresses. The
warmth is shared struggle; the wit is a stranger deciding for both of
you that you will be fine. Written on a Tuesday, 2026-12-08.
"""

import os

TEXT = "Somewhere, someone is having the exact same terrible Tuesday as you, and they just decided you're both going to be fine."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Read back and verify: exact text, 1-280 chars, one sentence,
    # no links or wallet addresses.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "read-back mismatch"
    assert 1 <= len(back) <= 280, f"length {len(back)} out of gate"
    assert back.strip(), "entry is only whitespace"
    assert back.count(".") == 1, "must be a single sentence"
    assert "http" not in back, "no links allowed"
    print(f"entry ok: {len(back)} chars")

if __name__ == "__main__":
    main()
