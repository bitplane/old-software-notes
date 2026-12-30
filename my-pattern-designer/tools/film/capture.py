"""Record one 1024 × 768 take and drive the guest via its private QEMU monitor."""
import argparse
import contextlib
import os
from pathlib import Path
import signal
import socket
import subprocess
import time


class Monitor:
    def __init__(self, path):
        self.connection = socket.socket(socket.AF_UNIX)
        self.connection.settimeout(12)
        self.connection.connect(str(path))
        self.read()
        self.x = 0
        self.y = 0

    def read(self):
        result = b""
        while not result.endswith(b"(qemu) "):
            data = self.connection.recv(65536)
            if not data:
                raise ConnectionError("Monitor disconnected")
            result += data
        return result

    def send(self, command):
        self.connection.sendall((command + "\n").encode())
        return self.read()

    def zero(self):
        for _ in range(9):
            self.send("mouse_move -200 -200")
            time.sleep(0.12)
        self.x = self.y = 0

    def move(self, x, y, pace=35):
        dx, dy = x - self.x, y - self.y
        steps = max(1, (max(abs(dx), abs(dy)) + pace - 1) // pace)
        last_x = last_y = 0
        for step in range(1, steps + 1):
            next_x = round(dx * step / steps)
            next_y = round(dy * step / steps)
            self.send(f"mouse_move {next_x - last_x} {next_y - last_y}")
            last_x, last_y = next_x, next_y
            time.sleep(0.07 if pace == 35 else 0.10)
        self.x, self.y = x, y

    def button(self, value):
        self.send(f"mouse_button {value}")
        time.sleep(0.12)

    def keys(self, text):
        for key in text.split():
            self.send("sendkey " + key)
            time.sleep(0.20)

    def type(self, text):
        punctuation = {" ": "spc", ":": "shift-semicolon", "\\": "backslash", ".": "dot"}
        for character in text:
            key = punctuation.get(character, character)
            if character.isupper():
                key = "shift-" + character.lower()
            self.send("sendkey " + key)
            time.sleep(0.14)

    def action(self, line):
        name, _, argument = line.partition(" ")
        if name == "keys":
            self.keys(argument)
        elif name == "type":
            self.type(argument)
        elif name in {"move", "click", "right", "drag"}:
            coordinates = list(map(int, argument.split()))
            self.move(*coordinates[:2])
            time.sleep(0.14)
            if name != "move":
                self.button(2 if name == "right" else 1)
                if name == "drag":
                    self.move(*coordinates[2:], pace=12)
                self.button(0)
        else:
            raise ValueError(f"Unknown action {name}")


@contextlib.contextmanager
def recording(work, display, name):
    directory = work / "takes"
    directory.mkdir(exist_ok=True)
    with (directory / f"{name}.log").open("w") as log:
        command = [
            "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "warning", "-n",
            "-f", "x11grab", "-draw_mouse", "0", "-framerate", "30",
            "-video_size", "1024x768", "-i", f":{display}",
            "-c:v", "libx264rgb", "-threads", "2", "-preset", "ultrafast",
            "-crf", "0", "-an", str(directory / f"{name}.mkv"),
        ]
        start = time.monotonic()
        capture = subprocess.Popen(command, stdout=log, stderr=log)
        try:
            time.sleep(0.7)
            if capture.poll() is not None:
                raise RuntimeError(f"Capture failed. See {log.name}")
            yield start
        finally:
            if capture.poll() is None:
                capture.send_signal(signal.SIGINT)
                capture.wait(timeout=15)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("name")
    parser.add_argument("actions", type=Path)
    args = parser.parse_args()
    if os.uname().nodename != "pc" or not 1510 <= args.display <= 1519:
        parser.error("Run in the workshop box on the assigned hidden display")
    work = args.work.resolve()
    monitor = Monitor(work / "vm/monitor.sock")
    monitor.zero()
    with recording(work, args.display, args.name) as start:
        for line in args.actions.read_text().splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            seconds, action = line.strip().split(maxsplit=1)
            time.sleep(max(0, start + float(seconds) - time.monotonic()))
            print(f"{time.monotonic() - start:.2f} {action}", flush=True)
            if action == "end":
                break
            monitor.action(action)
    monitor.connection.close()


if __name__ == "__main__":
    main()
