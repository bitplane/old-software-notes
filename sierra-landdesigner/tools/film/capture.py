#!/usr/bin/env python3
"""Record the QEMU Unix VNC framebuffer as a silent, 30 fps source clip."""
import argparse
from pathlib import Path
import socket
import struct
import subprocess
import threading
import time


def read(connection, count):
    data = bytearray(count)
    remaining = memoryview(data)
    while remaining:
        received = connection.recv_into(remaining)
        if not received:
            raise EOFError('Framebuffer connection closed')
        remaining = remaining[received:]
    return data


def connect(path):
    connection = socket.socket(socket.AF_UNIX)
    connection.connect(str(path))
    if read(connection, 12) != b'RFB 003.008\n':
        raise ValueError('Expected a local QEMU RFB 3.8 server')
    connection.sendall(b'RFB 003.008\n')
    methods = read(connection, read(connection, 1)[0])
    if 1 not in methods:
        raise ValueError('Expected a private Unix socket with no password')
    connection.sendall(b'\x01')
    if read(connection, 4) != bytes(4):
        raise ValueError('QEMU rejected the framebuffer connection')
    connection.sendall(b'\x01')
    width, height, name_length = struct.unpack('>HH16xI', read(connection, 24))
    read(connection, name_length)
    # Ask for little-endian BGRX pixels and raw rectangles only.
    connection.sendall(struct.pack('>B3xBBBBHHHBBB3x', 0, 32, 24, 0, 1, 255, 255, 255, 16, 8, 0))
    connection.sendall(struct.pack('>BBHi', 2, 0, 1, 0))
    return connection, width, height


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('socket', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--seconds', type=float, required=True)
    parser.add_argument('--clock', type=Path, help='write the monotonic clock at the first frame')
    args = parser.parse_args()
    connection, width, height = connect(args.socket)
    frame = bytearray(width * height * 4)
    latest = None
    first = threading.Event()
    stopping = threading.Event()
    failure = []

    def receive_updates():
        nonlocal latest
        incremental = 0
        try:
            while not stopping.is_set():
                connection.sendall(struct.pack('>BBHHHH', 3, incremental, 0, 0, width, height))
                kind = read(connection, 1)[0]
                if kind == 2:
                    continue
                if kind != 0:
                    raise ValueError(f'Unexpected VNC message {kind}')
                rectangles, = struct.unpack('>xH', read(connection, 3))
                for _ in range(rectangles):
                    x, y, w, h, encoding = struct.unpack('>HHHHi', read(connection, 12))
                    if encoding != 0 or x + w > width or y + h > height:
                        raise ValueError('Framebuffer size or encoding changed during recording')
                    stride = w * 4
                    pixels = memoryview(read(connection, stride * h))
                    for row in range(h):
                        base = ((y + row) * width + x) * 4
                        frame[base:base + stride] = pixels[row * stride:(row + 1) * stride]
                latest = bytes(frame)
                first.set()
                incremental = 1
        except (OSError, EOFError, ValueError) as error:
            if not stopping.is_set():
                failure.append(error)
                first.set()

    worker = threading.Thread(target=receive_updates, daemon=True)
    worker.start()
    if not first.wait(8) or failure:
        raise RuntimeError(f'No complete QEMU frame received: {failure}')
    command = ['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pixel_format', 'bgr0',
               '-video_size', f'{width}x{height}', '-framerate', '30', '-i', '-', '-an',
               '-c:v', 'libx264', '-preset', 'ultrafast', '-qp', '0', '-pix_fmt', 'yuv444p',
               '-threads', '3', str(args.output)]
    try:
        with subprocess.Popen(command, stdin=subprocess.PIPE) as encoder:
            print(f'Recording {width}x{height} to {args.output}', flush=True)
            start = time.monotonic()
            if args.clock:
                args.clock.write_text(f'{start:.9f}\n')
            for index in range(round(args.seconds * 30)):
                if failure:
                    raise RuntimeError('Framebuffer recording failed') from failure[0]
                time.sleep(max(0, start + index / 30 - time.monotonic()))
                encoder.stdin.write(latest)
            encoder.stdin.close()
            if encoder.wait():
                raise RuntimeError('FFmpeg could not encode the source clip')
    finally:
        stopping.set()
        connection.shutdown(socket.SHUT_RDWR)
        connection.close()
        worker.join(timeout=1)


if __name__ == '__main__':
    main()
