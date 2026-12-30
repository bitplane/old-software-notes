#!/usr/bin/env python3
"""Record the Xvfb root and its XFixes cursor without MIT-SHM."""
from array import array
import ctypes as C
import os
from pathlib import Path
import signal
import subprocess
import sys
import time

from PIL import Image

WIDTH, HEIGHT, FPS = 960, 540, 30


class XImage(C.Structure):
    _fields_ = [
        ("width", C.c_int), ("height", C.c_int), ("xoffset", C.c_int),
        ("format", C.c_int), ("data", C.c_void_p), ("byte_order", C.c_int),
        ("bitmap_unit", C.c_int), ("bitmap_bit_order", C.c_int),
        ("bitmap_pad", C.c_int), ("depth", C.c_int), ("stride", C.c_int),
        ("bits_per_pixel", C.c_int),
    ]


class Cursor(C.Structure):
    _fields_ = [
        ("x", C.c_short), ("y", C.c_short), ("width", C.c_ushort), ("height", C.c_ushort),
        ("hot_x", C.c_ushort), ("hot_y", C.c_ushort), ("serial", C.c_ulong),
        ("pixels", C.POINTER(C.c_ulong)),
    ]


def api(lib, name, result, *argtypes):
    f = getattr(lib, name)
    f.restype = result
    f.argtypes = argtypes
    return f


def screen():
    x11 = C.CDLL("libX11.so.6")
    fixes = C.CDLL("libXfixes.so.3")
    display = api(x11, "XOpenDisplay", C.c_void_p, C.c_char_p)(os.environ["DISPLAY"].encode())
    if not display:
        raise RuntimeError("Could not open the hidden display")
    root = api(x11, "XDefaultRootWindow", C.c_ulong, C.c_void_p)(display)
    grab = api(x11, "XGetImage", C.POINTER(XImage), C.c_void_p, C.c_ulong,
               C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_ulong, C.c_int)
    cursor = api(fixes, "XFixesGetCursorImage", C.POINTER(Cursor), C.c_void_p)
    destroy = api(x11, "XDestroyImage", C.c_int, C.POINTER(XImage))
    free = api(x11, "XFree", C.c_int, C.c_void_p)
    close = api(x11, "XCloseDisplay", C.c_int, C.c_void_p)
    saved_serial = None
    try:
        while True:
            data = grab(display, root, 0, 0, WIDTH, HEIGHT, -1, 2)
            if not data:
                raise RuntimeError("XGetImage could not read the job display")
            try:
                raw = data.contents
                if (raw.bits_per_pixel, raw.byte_order) != (32, 0):
                    raise RuntimeError("Expected a little-endian 32-bit XImage")
                img = Image.frombytes("RGB", (WIDTH, HEIGHT), C.string_at(raw.data, raw.stride * HEIGHT),
                                      "raw", "BGRX", raw.stride)
            finally:
                destroy(data)
            pointer = cursor(display)
            if pointer:
                try:
                    p = pointer.contents
                    if p.serial != saved_serial:
                        pixels = array("I", (p.pixels[i] & 0xFFFFFFFF for i in range(p.width * p.height)))
                        # XFixes gives premultiplied ARGB in host byte order.
                        pixels = pixels.tobytes()
                        art = Image.frombytes("RGBA", (p.width, p.height), pixels, "raw", "BGRA")
                        art = Image.frombytes("RGBa", art.size, art.tobytes()).convert("RGBA")
                        saved_serial = p.serial
                    img.paste(art, (p.x - p.hot_x, p.y - p.hot_y), art)
                finally:
                    free(pointer)
            yield img.tobytes()
    finally:
        close(display)


def main(path):
    finishing = False

    def stop(_signal, _frame):
        nonlocal finishing
        finishing = True

    signal.signal(signal.SIGTERM, stop)
    signal.signal(signal.SIGINT, stop)
    encoder = subprocess.Popen([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-nostdin", "-y",
        "-f", "rawvideo", "-pixel_format", "rgb24", "-video_size", f"{WIDTH}x{HEIGHT}",
        "-framerate", str(FPS), "-i", "pipe:0", "-c:v", "libx264rgb",
        "-preset", "ultrafast", "-crf", "14", "-g", "30", "-bf", "0", "-threads", "2",
        str(path),
    ], stdin=subprocess.PIPE, start_new_session=True)
    images = screen()
    try:
        previous = next(images)
        start = time.monotonic()
        encoder.stdin.write(previous)
        count = 1
        print(start, flush=True)
        while not finishing:
            remaining = start + count / FPS - time.monotonic()
            time.sleep(max(remaining, 0))
            latest = next(images)
            current = int((time.monotonic() - start) * FPS)
            for _ in range(max(0, current - count)):
                encoder.stdin.write(previous)
                count += 1
            encoder.stdin.write(latest)
            count += 1
            previous = latest
    finally:
        images.close()
        encoder.stdin.close()
        if encoder.wait(timeout=15):
            raise RuntimeError("FFmpeg could not finish encoding the capture")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
