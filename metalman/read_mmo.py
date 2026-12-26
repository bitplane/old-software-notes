#!/usr/bin/env python3
"""Inspect a MetalMan Operations file and emit JSON. Uses only the standard library."""

import argparse
import json
from pathlib import Path
from struct import iter_unpack, unpack_from


RECORD_NAMES = {
    0: "header",
    10: "drawing_information",
    100: "stock",
    200: "design_note",
    300: "tool",
    400: "operation",
}
BEND_RADIUS_OFFSET = {20400: 124, 20404: 132, 20405: 124}


def c_string(data):
    return data.split(b"\0", 1)[0].decode("cp1252", errors="replace").rstrip()


def read_records(data):
    """Read the full record stream, including unknown record kinds."""
    offset = 0
    while offset < len(data):
        if len(data) - offset < 4:
            raise ValueError(f"truncated record header at 0x{offset:X}")
        kind, size = unpack_from("<HH", data, offset)
        end = offset + 4 + size
        if size < 2 or size % 2 or end > len(data):
            raise ValueError(f"invalid record length {size} at 0x{offset:X}")
        payload = data[offset + 4 : end - 2]
        checksum = unpack_from("<H", data, end - 2)[0]
        actual = sum(word for (word,) in iter_unpack("<H", payload)) & 0xFFFF
        if checksum != actual:
            raise ValueError(
                f"record checksum mismatch at 0x{offset:X}: "
                f"stored {checksum:04X}, computed {actual:04X}"
            )
        record = {
            "offset": offset,
            "kind": kind,
            "name": RECORD_NAMES.get(kind, "unknown"),
            "size": size,
            "checksum": checksum,
        }
        yield record, payload
        offset = end


def read_tool(record, payload):
    if len(payload) != 250:
        raise ValueError(f"unexpected tool record size at 0x{record['offset']:X}")
    tool_id = unpack_from("<I", payload)[0]
    tool_kind = unpack_from("<I", payload, 8)[0]
    tool = {
        "id": tool_id,
        "record_offset": record["offset"],
        "tool_kind": tool_kind,
        "name": c_string(payload[48:64]),
        "direction": unpack_from("<3d", payload, 16),
        "size_words": unpack_from("<4i", payload, 124),
    }
    if tool_kind in BEND_RADIUS_OFFSET:
        radius_word = unpack_from("<i", payload, BEND_RADIUS_OFFSET[tool_kind])[0]
        tool["inside_radius_in"] = radius_word / 20_000
    return tool


def read_mmo(data):
    """Read stock, notes, tools and operations from the observed MMO layouts."""
    stream = list(read_records(data))
    if not stream or stream[0][0]["kind"] != 0 or c_string(stream[0][1][:12]) != "MetalMan":
        raise ValueError("missing MetalMan header")

    version = c_string(stream[0][1][12:28])
    stocks = [payload for record, payload in stream if record["kind"] == 100]
    if len(stocks) != 1 or len(stocks[0]) not in (250, 506):
        raise ValueError("expected one stock record of 252 or 508 bytes")
    stock_data = stocks[0]
    v2 = len(stock_data) == 506
    thickness, length, width = unpack_from("<3d", stock_data, 8)
    stock = {
        "thickness_in": thickness,
        "length_in": length,
        "width_in": width,
        "material": c_string(stock_data[72:104]),
        "alloy": c_string(stock_data[104:136]),
    }

    tools = []
    latest_tool = {}
    operations = []
    point_shift = 12 if v2 else 0
    reference_shift = 4 if v2 else 0
    for record, payload in stream:
        if record["kind"] == 300:
            tool = read_tool(record, payload)
            tools.append(tool)
            latest_tool[tool["id"]] = tool
            continue
        if record["kind"] != 400:
            continue
        if len(payload) != 378:
            raise ValueError(f"unexpected operation record size at 0x{record['offset']:X}")
        tool_id, operation_id = unpack_from("<II", payload, 4)
        tool = latest_tool.get(tool_id)
        if tool is None:
            raise ValueError(f"operation {operation_id} has no preceding tool {tool_id}")
        direction = unpack_from("<3d", payload, 260 + point_shift)
        operation = {
            "id": operation_id,
            "tool_id": tool_id,
            "tool_record_offset": tool["record_offset"],
            "name": c_string(payload[12:28]),
            "pattern_words": unpack_from("<HH", payload),
            "reference_flags": unpack_from("<I", payload, 28 + reference_shift)[0],
            "reference_words": unpack_from("<4I", payload, 32 + reference_shift),
            "xy_reference_correction_in": unpack_from("<2d", payload, 64 + reference_shift),
            "start_in": unpack_from("<3d", payload, 212 + point_shift),
            "end_in": unpack_from("<3d", payload, 236 + point_shift),
            "direction": direction,
            "rotation_deg": unpack_from("<d", payload, 284 + point_shift)[0],
        }
        if "inside_radius_in" in tool:
            z = direction[2]
            operation["bend_angle_deg"] = 90 * abs(z)
            operation["bend_direction"] = "up" if z < 0 else "down" if z > 0 else "flat"
        operations.append(operation)

    return {
        "version": version,
        "units": "inches",
        "stock": stock,
        "notes": [
            c_string(payload)
            for record, payload in stream
            if record["kind"] == 200
        ],
        "tools": tools,
        "operations": operations,
        "records": [record for record, _ in stream],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="input .MMO part")
    args = parser.parse_args()
    try:
        part = read_mmo(args.file.read_bytes())
        output = json.dumps(part, allow_nan=False, indent=2, ensure_ascii=True)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{args.file}: {error}\n")
    print(output)


if __name__ == "__main__":
    main()
