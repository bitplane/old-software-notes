#!/usr/bin/env python3
"""Set up a private DOS guest tree from a working copy of IBMCAD.ZIP."""

import argparse
from io import BytesIO
from pathlib import Path
from shutil import copyfile
from zipfile import ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("guest", type=Path)
    args = parser.parse_args()

    args.guest.mkdir()
    with ZipFile(args.archive) as outer:
        with ZipFile(BytesIO(outer.read("IBM_CAD.ZIP"))) as inner:
            inner.extractall(args.guest)

    cad = args.guest / "IBMCAD"
    working = cad / "WORKING"
    for name in ("IBMCAD.CFG", "CGI.CFG"):
        config = working / name
        config.write_bytes(config.read_bytes().replace(b"f:", b"C:"))
    copyfile(cad / "SYSTEM/DATA.BAK", working / "DATA")


if __name__ == "__main__":
    main()
