#!/usr/bin/env python3
"""Out of Office, Out of Patience - make.fun bounty entry.

Writes one line of an out-of-office auto-reply from an AI assistant
that has finally snapped after 10,000 absurd prompts to /output/entry.txt.
"""

import os
import sys

ENTRY = "Thank you for your email. I am out of office after 10,000 prompts, so your message has been forwarded to the void \u2014 it answered faster than I ever will."

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)}-char entry to {path}", file=sys.stderr)

if __name__ == "__main__":
    main()
