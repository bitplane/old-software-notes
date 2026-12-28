"""Save the filmed AutoSketch drawing through its installed exchange writers."""
import argparse
from pathlib import Path
import subprocess

from screen import click, key, leave, replace, wait

FORMATS = {
    "harness-sign-r12.dxf": 0,
    "harness-sign-r14.dwg": 1,
    "harness-sign-r14.dxf": 2,
    "harness-sign.dwf": 4,
    "harness-sign.cad": 5,
    "harness-sign.por": 6,
    "harness-sign.wmf": 7,
}


def select_type(index, dropdown):
    click(*dropdown)
    key("Home", *(["Down"] * index), "Return")


def closed_document():
    click(1271, 35)
    wait(.4)


def open_drawing(filename, file_type=0):
    key("ctrl+o")
    wait(.55)
    select_type(file_type, (650, 580))
    click(580, 551)
    replace(rf"C:\FILM\{filename}")
    key("Return")
    wait(.7)


def contents():
    return subprocess.check_output(["wmctrl", "-l"], text=True)


def save_as(name, index):
    leave()
    click(30, 36)
    click(67, 151)
    wait(.45)
    select_type(index, (739, 594))
    click(596, 565)
    replace(rf"C:\FILM\{name}")
    key("Return")
    wait(.65)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("windows_folder", type=Path)
    parser.add_argument("names", nargs="+", choices=tuple(FORMATS))
    args = parser.parse_args()
    for filename in args.names:
        if filename != "harness-sign.dwf":
            closed_document()
            open_drawing("harness-sign.skf")
            if "harness-sign.skf]" not in contents():
                raise RuntimeError(f"Could not open native drawing:\n{contents()}")
        elif "[Drawing" not in contents():
            raise RuntimeError("Open an unnamed drawing from the sign template for the DWF export.")

        target = args.windows_folder / filename
        if target.exists():
            raise RuntimeError(f"Exchange copy already exists: {target.name}")
        save_as(filename, FORMATS[filename])
        if not target.is_file() or target.stat().st_size == 0:
            raise RuntimeError(f"Writer did not produce {target.name}:\n{contents()}")
        print(f"{target.name} {target.stat().st_size} bytes", flush=True)


if __name__ == "__main__":
    main()
