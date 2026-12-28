#!/usr/bin/env python3
"""Drive the DOSBox-X client on this film job's assigned Xvfb displays."""

import ctypes
import os
import re
import subprocess
import time


class Guest:
    def __init__(self, display):
        if display not in {f":{number}" for number in range(1710, 1720)}:
            raise ValueError("Use an assigned hidden display, :1710 through :1719")
        self.env = dict(os.environ, DISPLAY=display)
        self.x11 = ctypes.CDLL("libX11.so.6")
        self.xtest = ctypes.CDLL("libXtst.so.6")
        self.x11.XOpenDisplay.argtypes = (ctypes.c_char_p,)
        self.x11.XOpenDisplay.restype = ctypes.c_void_p
        self.x11.XFlush.argtypes = (ctypes.c_void_p,)
        self.x11.XCloseDisplay.argtypes = (ctypes.c_void_p,)
        self.xtest.XTestFakeMotionEvent.argtypes = (
            ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_ulong
        )
        self.xtest.XTestFakeButtonEvent.argtypes = (
            ctypes.c_void_p, ctypes.c_uint, ctypes.c_int, ctypes.c_ulong
        )
        self.xtest.XTestFakeKeyEvent.argtypes = self.xtest.XTestFakeButtonEvent.argtypes
        self.connection = self.x11.XOpenDisplay(display.encode())
        if not self.connection:
            raise RuntimeError(f"Cannot open {display}")
        self.window = self.xdo("search", "--onlyvisible", "--class", "dosbox-x").strip()
        if not self.window.isdecimal():
            raise RuntimeError(f"Expected a single DOSBox-X window, found {self.window!r}")
        self.xdo("windowfocus", self.window)
        self.refresh()

    def close(self):
        if self.connection:
            self.x11.XCloseDisplay(self.connection)
            self.connection = None

    def exit_with(self, *args):
        self.close()
        # DOSBox-X exits on this input, so Xvfb may shut down before xdotool returns.
        subprocess.run(["xdotool", *args], env=self.env, stderr=subprocess.DEVNULL)

    def xdo(self, *args):
        return subprocess.check_output(["xdotool", *args], env=self.env, text=True)

    def refresh(self):
        info = subprocess.check_output(["xwininfo", "-id", self.window], env=self.env, text=True)
        self.x, self.y, self.width, self.height = (
            int(re.search(rf"{label}:\s*(-?\d+)", info)[1])
            for label in ("Absolute upper-left X", "Absolute upper-left Y", "Width", "Height")
        )
        location = self.xdo("getmouselocation", "--shell").splitlines()
        self.pointer = (int(location[0][2:]), int(location[1][2:]))

    def move(self, x, y, seconds=0.65):
        start_x, start_y = self.pointer
        end_x, end_y = self.x + x, self.y + y
        steps = max(1, round(seconds * 60))
        start = time.monotonic()
        for step in range(1, steps + 1):
            fraction = step / steps
            easing = fraction ** 2 * (3 - 2 * fraction)
            self.xtest.XTestFakeMotionEvent(
                self.connection, 0,
                round(start_x + (end_x - start_x) * easing),
                round(start_y + (end_y - start_y) * easing), 0,
            )
            self.x11.XFlush(self.connection)
            time.sleep(max(0, start + seconds * fraction - time.monotonic()))
        self.pointer = (end_x, end_y)

    def click(self, x, y, seconds=0.65):
        self.move(x, y, seconds)
        time.sleep(0.16)
        for pressed in (True, False):
            self.xtest.XTestFakeButtonEvent(self.connection, 1, pressed, 0)
            self.x11.XFlush(self.connection)
            time.sleep(0.13)

    def press(self, key):
        if key in ("F6", "F9"):
            for pressed in (True, False):
                self.xtest.XTestFakeKeyEvent(self.connection, {"F6": 72, "F9": 75}[key], pressed, 0)
                self.x11.XFlush(self.connection)
                time.sleep(0.12)
        else:
            self.xdo("key", "--delay", "105", key)

    def enter(self, value):
        self.xdo("type", "--delay", "135", "--", value)
        time.sleep(0.32)
        self.press("Return")

    def returns(self, count):
        self.xdo("key", "--repeat", str(count), "--delay", "190", "Return")

    def screenshot(self, path):
        subprocess.run(["import", "-silent", "-window", self.window, str(path)],
                       env=self.env, check=True)
