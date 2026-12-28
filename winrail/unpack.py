#!/usr/bin/env python3
"""Extract the WinRail 5.0 Demo program and manuals from this Wise installer."""

import argparse
import hashlib
import struct
import zlib
from pathlib import Path

INSTALLER_SHA256 = "95adff8191042d7f204a3ef533095207f15c5192a48d225504a545c2156e5803"
FIRST_MEMBER = 0x3821
FILES = {
    17: "Gleisplaene/3D-Demo.ral",
    18: "PCLib.dll",
    19: "Partcomp.rtf",
    20: "PartComp.exe",
    21: "pcc.exe",
    23: "WinRail.exe",
    24: "Winrail.hlp",
    25: "Winrail.cnt",
    26: "Handbuch.rtf",
    27: "bestell.txt",
    28: "UEBOG.TXT",
    29: "readme.txt",
    30: "Gleisplaene/3DDemo5.ral",
    33: "H0/Demo.bdf",
    34: "H0/Demo.blb",
    35: "pCheck3D.exe",
}


def unpack(installer: Path, destination: Path) -> None:
    data = installer.read_bytes()
    if hashlib.sha256(data).hexdigest() != INSTALLER_SHA256:
        raise ValueError("This helper expects the exact WinRail 5.0 Demo archive listed in the running notes")

    files = {}
    offset = FIRST_MEMBER
    archive = memoryview(data)
    for index in range(max(FILES) + 1):
        inflater = zlib.decompressobj(wbits=-15)
        content = inflater.decompress(archive[offset:])
        end = len(data) - len(inflater.unused_data)
        if not inflater.eof or end + 4 > len(data):
            raise ValueError(f"Incomplete member {index}")
        checksum, = struct.unpack_from("<I", data, end)
        if checksum != zlib.crc32(content):
            raise ValueError(f"CRC mismatch in member {index}")
        if index in FILES:
            files[FILES[index]] = content
        offset = end + 4

    destination.mkdir(parents=True, exist_ok=False)
    for name, content in files.items():
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(content)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("installer", type=Path)
    parser.add_argument("destination", type=Path, help="new directory for the extracted program")
    arguments = parser.parse_args()
    try:
        unpack(arguments.installer, arguments.destination)
    except (OSError, ValueError, zlib.error) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
