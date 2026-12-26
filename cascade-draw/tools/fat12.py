"""Read the root directory of the Cascade work floppy and copy out DWGs."""
import argparse
from pathlib import Path
import re
import struct


class Floppy:
    def __init__(self, data):
        self.data = data
        sector, sectors_per_cluster, reserved, copies, entries = struct.unpack_from(
            "<HBHBH", data, 11
        )
        sectors_per_fat = struct.unpack_from("<H", data, 22)[0]
        self.fat_offset = reserved * sector
        root = self.fat_offset + copies * sectors_per_fat * sector
        self.directory = data[root:root + entries * 32]
        self.cluster_size = sectors_per_cluster * sector
        self.data_offset = root + ((entries * 32 + sector - 1) // sector) * sector
        if data[54:62] != b"FAT12   " or sector != 512 or self.cluster_size < sector:
            raise ValueError("Expected the Cascade FAT12 work floppy")

    def drawings(self):
        for offset in range(0, len(self.directory), 32):
            entry = self.directory[offset:offset + 32]
            if not entry[0]:
                break
            if entry[0] == 0xE5 or entry[11] & 0x18:
                continue
            stem = entry[:8].rstrip(b" ")
            if entry[8:11] == b"DWG" and re.fullmatch(rb"[A-Z0-9_]{1,8}", stem):
                cluster, size = struct.unpack_from("<HI", entry, 26)
                yield stem.decode("ascii") + ".DWG", self.read_chain(cluster, size)

    def read_chain(self, cluster, size):
        visited = set()
        data = bytearray()
        while cluster < 0xFF8:
            if cluster < 2 or cluster in visited:
                raise ValueError("Broken FAT12 chain")
            visited.add(cluster)
            start = self.data_offset + (cluster - 2) * self.cluster_size
            if start + self.cluster_size > len(self.data):
                raise ValueError("FAT12 cluster beyond end of image")
            data.extend(self.data[start:start + self.cluster_size])
            entry = self.fat_offset + cluster * 3 // 2
            value = struct.unpack_from("<H", self.data, entry)[0]
            cluster = (value >> 4) if cluster & 1 else (value & 0xFFF)
        if not len(data) - self.cluster_size < size <= len(data):
            raise ValueError("Inconsistent FAT12 file size")
        return bytes(data[:size])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path, nargs="?")
    args = parser.parse_args()
    for name, contents in Floppy(args.image.read_bytes()).drawings():
        print(f"{name:12} {len(contents):6}")
        if args.output:
            (args.output / name).write_bytes(contents)


if __name__ == "__main__":
    main()
