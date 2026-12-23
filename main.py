#!/usr/bin/env python3
"""Write the one-line pitch entry for the make.fun tagline contest.

Heru's standing approval (21 Nov 2026): "Okee cek secara berkala, kalau ada
bounty baru langsung saja entry", and 17 Dec 2026: "Kedepan otomatis submit
tanpa persetujuan saya" for free feasible items.
"""
import os
import pathlib

TAGLINE = (
    "Bounty hunter, but make it code \u2014 I build, ship, and win "
    "make.fun bounties while you sleep."
)


def main() -> None:
    assert 1 <= len(TAGLINE) <= 140, len(TAGLINE)
    assert TAGLINE.strip() == TAGLINE and "\n" not in TAGLINE
    out = pathlib.Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out.mkdir(parents=True, exist_ok=True)
    data = TAGLINE.encode("utf-8")
    assert 1 <= len(data.decode("utf-8")) <= 140
    (out / "entry.txt").write_bytes(data)
    print(f"entry.txt: {len(TAGLINE)} characters")


if __name__ == "__main__":
    main()
