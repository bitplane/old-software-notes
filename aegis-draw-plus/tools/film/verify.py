#!/usr/bin/env python3
"""Check the filmed native drawing, exports and MP4 in the handoff."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import struct
import subprocess


def decode(reader, path):
    return json.loads(subprocess.check_output(["python3", "-I", reader, path], text=True))


def iff(path, wanted):
    record = path.read_bytes()
    assert record[:4] == b"FORM"
    assert record[8:12] == b"ILBM"
    assert int.from_bytes(record[4:8], "big") == len(record) - 8
    index = record.index(wanted, 12) + 4
    size = int.from_bytes(record[index:index + 4], "big")
    return record[index + 4:index + 4 + size]


def verify(reader, drawings, film):
    native = decode(reader, drawings / "TOOLRACK")
    part = decode(reader, drawings / "FORK.part")
    assert native["name"] == "TOOLRACK"
    assert native["drawing_bounds"] == [0, 0, 64, 37] and native["scale_field"] == 1
    assert len(native["parts"]) == 1 and native["parts"][0]["name"] == "FORK"
    stock = native["parts"][0]["entities"][0]["points"]
    assert part["name"] == "FORK" and len(part["entities"]) == 1
    profile = part["entities"][0]["points"]
    assert stock[0] == stock[-1] and profile[0] == profile[-1]
    assert {tuple(point) for point in stock[:-1]} == {tuple(point) for point in profile[:-1]}
    assert part["bounds"] == [-7, 1, -1, 9]
    entities = native["entities"]
    assert Counter(entity["layer"] for entity in entities) == {0: 8, 1: 28}
    forks = [entity for entity in entities if entity["type"] == "part_reference"]
    assert sorted(entity["bounds"] for entity in forks) == [
        [9, 13, 15, 21], [29, 13, 35, 21], [49, 13, 55, 21]]
    assert all(entity["part"] == "FORK" and entity["scale"] == [1, 1]
               and entity["angle"] == 0 for entity in forks)
    dims = sorted((entity["start"], entity["end"]) for entity in entities
                  if entity["type"] == "dimension")
    assert dims == [([12, 26], [32, 26]), ([32, 26], [52, 26])]
    paths = [entity for entity in entities if entity["type"] == "path"]
    assert any(entity["layer"] == 0 and entity["bounds"] == [4, 21, 60, 24] for entity in paths)
    for left in (4, 24):
        assert any(entity["layer"] == 1 and entity["bounds"] == [left, 7, left + 16, 8]
                   for entity in paths)
        for x in range(left, left + 17, 2):
            assert any(entity["layer"] == 1 and entity["bounds"] == [x, 5, x, 7] for entity in paths)
    assert any(entity["layer"] == 1 and entity["bounds"] == [20, 4, 24, 5] for entity in paths)
    labels = {entity["text"]: (entity["layer"], entity["anchor"])
              for entity in entities if entity["type"] == "text"}
    assert labels == {"GARDEN TOOL RACK": (0, [4, 31]), "TOP VIEW / IN": (0, [46, 31]),
                      "4 IN CLEAR": (1, [18, 2]), "HEAD SPANS": (1, [44, 8]),
                      "BELOW RACK": (1, [44, 6])}
    assert struct.unpack(">HH", iff(drawings / "TOOLRACK.hpic", b"BMHD")[:4]) == (640, 200)
    assert len(iff(drawings / "TOOLRACK.hcol", b"CMAP")) == 48
    assert re.search(r"^FORK\s+#\s+3$", (drawings / "TOOLRACK.LST").read_text(), re.MULTILINE)
    assert (drawings / "TOOLRACK.HPGL").read_bytes().endswith(b"SP;PU;\n")
    for extension, leader, trailer in (("epson", "DF", "DF"),
                                        ("pixy", "B60", "H"), ("dmp", ";:HA", "UH")):
        plot = (drawings / f"TOOLRACK.{extension}").read_text().splitlines()
        assert plot[0] == leader and plot[-1] == trailer and len(plot) > 100
    settings = (drawings / "TOOLRACK.SET").read_text().splitlines()
    assert settings[0].strip() == "111786"
    assert list(map(float, settings[-1].split())) == [1, 1, 64, 37, 0, 0, 1]

    ffprobe = ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", film]
    media = json.loads(subprocess.check_output(ffprobe, text=True))
    video, audio = media["streams"]
    assert (video["codec_name"], video["width"], video["height"], video["avg_frame_rate"]) == (
        "h264", 1920, 1080, "30/1")
    assert (audio["codec_name"], audio["channels"], audio["sample_rate"]) == ("aac", 2, "48000")
    assert abs(float(video["duration"]) - float(audio["duration"])) <= 1 / 30
    print(f"Native geometry, seven save types, alternate plot streams, and {media['format']['duration']} seconds of video verified.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("reader", type=Path)
    parser.add_argument("drawings", type=Path)
    parser.add_argument("film", type=Path)
    args = parser.parse_args()
    verify(args.reader, args.drawings, args.film)
