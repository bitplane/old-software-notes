#!/usr/bin/env python3
"""Capture a private X screen, compositing the real XFixes cursor over XGetImage."""
import ctypes as c
import os
import re
import subprocess
import sys
import threading
import time

import numpy as np

WIDTH, HEIGHT, FPS = 1024, 768, 30


class XImage(c.Structure):
    _fields_ = [('width', c.c_int), ('height', c.c_int), ('xoffset', c.c_int),
                ('format', c.c_int), ('data', c.c_void_p), ('byte_order', c.c_int),
                ('bitmap_unit', c.c_int), ('bitmap_bit_order', c.c_int), ('bitmap_pad', c.c_int),
                ('depth', c.c_int), ('bytes_per_line', c.c_int), ('bits_per_pixel', c.c_int)]


class Cursor(c.Structure):
    _fields_ = [('x', c.c_short), ('y', c.c_short), ('width', c.c_ushort),
                ('height', c.c_ushort), ('xhot', c.c_ushort), ('yhot', c.c_ushort),
                ('serial', c.c_ulong), ('pixels', c.POINTER(c.c_ulong))]


def bind(lib, name, result, *args):
    method = getattr(lib, name)
    method.restype = result
    method.argtypes = args
    return method


class Screen:
    def __init__(self, display):
        x11 = c.CDLL('libX11.so.6')
        fixes = c.CDLL('libXfixes.so.3')
        self.display = bind(x11, 'XOpenDisplay', c.c_void_p, c.c_char_p)(display.encode())
        if not self.display:
            raise RuntimeError(f'Cannot connect to {display}')
        self.root = bind(x11, 'XDefaultRootWindow', c.c_ulong, c.c_void_p)(self.display)
        self.get_image = bind(x11, 'XGetImage', c.POINTER(XImage), c.c_void_p, c.c_ulong,
                              c.c_int, c.c_int, c.c_uint, c.c_uint, c.c_ulong, c.c_int)
        self.get_cursor = bind(fixes, 'XFixesGetCursorImage', c.POINTER(Cursor), c.c_void_p)
        self.destroy = bind(x11, 'XDestroyImage', c.c_int, c.POINTER(XImage))
        self.free = bind(x11, 'XFree', c.c_int, c.c_void_p)
        self.close = bind(x11, 'XCloseDisplay', c.c_int, c.c_void_p)
        self.serial = None
        self.cursor = None

    def frame(self):
        image = self.get_image(self.display, self.root, 0, 0, WIDTH, HEIGHT, 0xFFFFFFFF, 2)
        if not image:
            raise RuntimeError('XGetImage failed')
        try:
            data = image.contents
            if (data.bits_per_pixel, data.bytes_per_line, data.byte_order) != (32, WIDTH * 4, 0):
                raise RuntimeError('The capture needs little-endian Xvfb at 24-bit depth')
            pixels = (c.c_ubyte * (WIDTH * HEIGHT * 4)).from_address(data.data)
            frame = np.ctypeslib.as_array(pixels).reshape(HEIGHT, WIDTH, 4)
            self.paint_cursor(frame)
            return frame.tobytes()
        finally:
            self.destroy(image)

    def paint_cursor(self, frame):
        pointer = self.get_cursor(self.display)
        if not pointer:
            raise RuntimeError('XFixes did not return the mouse cursor')
        try:
            tip = pointer.contents
            if tip.serial != self.serial:
                pixels = np.ctypeslib.as_array(tip.pixels, shape=(tip.width * tip.height,))
                self.cursor = pixels.astype('<u4').view(np.uint8).reshape(tip.height, tip.width, 4)
                self.serial = tip.serial
            left, top = tip.x - tip.xhot, tip.y - tip.yhot
            x, y = max(0, left), max(0, top)
            r, b = min(WIDTH, left + tip.width), min(HEIGHT, top + tip.height)
            if x >= r or y >= b:
                return
            source = self.cursor[y-top:b-top, x-left:r-left, :].astype(np.uint16)
            target = frame[y:b, x:r, :3]
            target[:] = source[:, :, :3] + (target * (255 - source[:, :, 3:]) + 127) // 255
        finally:
            self.free(pointer)


def main(destination):
    display = os.environ.get('DISPLAY', '')
    if not re.fullmatch(r':100[0-9]', display):
        raise ValueError('Use a hidden display in :1000–:1009')
    screen = Screen(display)
    stop = threading.Event()

    def stop_when_signaled():
        sys.stdin.readline()
        stop.set()

    threading.Thread(target=stop_when_signaled, daemon=True).start()
    try:
        with subprocess.Popen([
            'ffmpeg', '-y', '-nostdin', '-hide_banner', '-loglevel', 'error', '-f', 'rawvideo',
            '-pixel_format', 'bgr0', '-video_size', f'{WIDTH}x{HEIGHT}', '-framerate', str(FPS),
            '-i', 'pipe:0', '-an', '-c:v', 'libx264', '-threads', '2', '-filter_threads', '2',
            '-preset', 'ultrafast', '-tune', 'zerolatency', '-crf', '10', '-pix_fmt', 'yuv444p',
            '-flush_packets', '1', destination,
        ], stdin=subprocess.PIPE) as encoder:
            try:
                frame = screen.frame()
                clock = time.monotonic()
                encoder.stdin.write(frame)
                print(f'{clock:.9f}', flush=True)
                index = 1
                while not stop.is_set():
                    stop.wait(max(0, clock + index / FPS - time.monotonic()))
                    due = int((time.monotonic() - clock) * FPS)
                    while index < due:
                        encoder.stdin.write(frame)
                        index += 1
                    frame = screen.frame()
                    encoder.stdin.write(frame)
                    index += 1
            finally:
                encoder.stdin.close()
            if encoder.wait(timeout=12):
                raise RuntimeError('FFmpeg capture failed')
    finally:
        screen.close(screen.display)


if __name__ == '__main__':
    main(sys.argv[1])
