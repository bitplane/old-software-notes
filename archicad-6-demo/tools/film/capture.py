#!/usr/bin/env python3
"""Capture the hidden X11 display, including the real XFixes cursor image."""
from ctypes import (
    CDLL, POINTER, Structure, c_char_p, c_int, c_short, c_uint, c_ulong,
    c_ushort, c_void_p, string_at,
)
import os
from pathlib import Path
import signal
import subprocess as sp
import sys
import time


WIDTH, HEIGHT, FPS = 1024, 768, 30


class Image(Structure):
    _fields_ = [
        ('width', c_int), ('height', c_int), ('xoffset', c_int),
        ('format', c_int), ('data', c_void_p), ('byte_order', c_int),
        ('bitmap_unit', c_int), ('bitmap_bit_order', c_int),
        ('bitmap_pad', c_int), ('depth', c_int), ('bytes_per_line', c_int),
        ('bits_per_pixel', c_int), ('red_mask', c_ulong),
        ('green_mask', c_ulong), ('blue_mask', c_ulong),
    ]


class Cursor(Structure):
    _fields_ = [
        ('x', c_short), ('y', c_short), ('width', c_ushort),
        ('height', c_ushort), ('xhot', c_ushort), ('yhot', c_ushort),
        ('serial', c_ulong), ('pixels', POINTER(c_ulong)),
    ]


def bind(library, name, result, *arguments):
    function = getattr(library, name)
    function.restype = result
    function.argtypes = arguments
    return function


def composite_cursor(frame, cursor):
    left, top = cursor.x - cursor.xhot, cursor.y - cursor.yhot
    for row in range(max(0, -top), min(cursor.height, HEIGHT - top)):
        for column in range(max(0, -left), min(cursor.width, WIDTH - left)):
            pixel = cursor.pixels[row * cursor.width + column]
            alpha = (pixel >> 24) & 255
            if not alpha:
                continue
            offset = ((top + row) * WIDTH + left + column) * 4
            for channel in range(3):
                foreground = (pixel >> (channel * 8)) & 255
                background = frame[offset + channel]
                frame[offset + channel] = min(255, foreground + background * (255 - alpha) // 255)


def capture(output):
    x11 = CDLL('libX11.so.6')
    fixes = CDLL('libXfixes.so.3')
    open_display = bind(x11, 'XOpenDisplay', c_void_p, c_char_p)
    root_window = bind(x11, 'XDefaultRootWindow', c_ulong, c_void_p)
    get_image = bind(x11, 'XGetImage', POINTER(Image), c_void_p, c_ulong,
                     c_int, c_int, c_uint, c_uint, c_ulong, c_int)
    destroy_image = bind(x11, 'XDestroyImage', c_int, POINTER(Image))
    free = bind(x11, 'XFree', c_int, c_void_p)
    close_display = bind(x11, 'XCloseDisplay', c_int, c_void_p)
    get_cursor = bind(fixes, 'XFixesGetCursorImage', POINTER(Cursor), c_void_p)
    display = open_display(None)
    if not display:
        raise RuntimeError('Cannot open the job display')
    root = root_window(display)
    encoder = sp.Popen([
        'ffmpeg', '-nostdin', '-hide_banner', '-loglevel', 'warning', '-n',
        '-use_wallclock_as_timestamps', '1', '-f', 'rawvideo', '-pixel_format', 'bgr0', '-video_size',
        f'{WIDTH}x{HEIGHT}', '-framerate', str(FPS), '-i', 'pipe:0', '-an',
        '-c:v', 'libx264', '-threads', '4', '-preset', 'ultrafast', '-crf', '12',
        '-vf', f'fps={FPS}', '-pix_fmt', 'yuv420p', str(output),
    ], stdin=sp.PIPE)
    started = time.monotonic()
    count = 0
    try:
        while True:
            time.sleep(max(0, started + count / FPS - time.monotonic()))
            picture = get_image(display, root, 0, 0, WIDTH, HEIGHT, c_ulong(-1).value, 2)
            if not picture:
                raise RuntimeError('XGetImage failed')
            try:
                info = picture.contents
                if (info.bits_per_pixel, info.bytes_per_line, info.byte_order) != (32, WIDTH * 4, 0):
                    raise RuntimeError('Use a 24-bit 1024x768 little-endian Xvfb display')
                frame = bytearray(string_at(info.data, WIDTH * HEIGHT * 4))
            finally:
                destroy_image(picture)
            cursor = get_cursor(display)
            if not cursor:
                raise RuntimeError('XFixes did not return the cursor')
            try:
                composite_cursor(frame, cursor.contents)
            finally:
                free(cursor)
            if not count:
                print(started, flush=True)
            encoder.stdin.write(frame)
            count = max(count + 1, int((time.monotonic() - started) * FPS))
    except KeyboardInterrupt:
        pass
    finally:
        encoder.stdin.close()
        encoder.wait(timeout=15)
        close_display(display)
    if encoder.returncode:
        raise RuntimeError(f'FFmpeg returned {encoder.returncode}')


if __name__ == '__main__':
    dpy = os.environ.get('DISPLAY', '')
    if dpy not in {f':{number}' for number in range(1540, 1550)}:
        sys.exit('Capture requires a reserved hidden job display.')
    signal.signal(signal.SIGTERM, signal.default_int_handler)
    capture(Path(sys.argv[1]))
