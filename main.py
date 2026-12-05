#!/usr/bin/env python3
"""Write one Bitcoin price call, to /output/entry.txt.

The call is "$43,100" for the Binance BTC/USDT daily close at 00:00 UTC
on 2026-12-07: Bitcoin steadies above the $41,666 crash low after $3.6B
of longs were flushed, but the bounce stalls under $44,500 where Friday's
sellers reload. 155 characters, inside the competition gate of 1-280
characters, plain UTF-8 text, single line, no trailing newline. Python 3,
standard library only, no network.
"""

import os

ENTRY = """$43,100. Bitcoin steadies above the $41,666 crash low after $3.6B of longs were flushed, but the bounce stalls under $44,500 where Friday's sellers reload."""

# The entry call, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
