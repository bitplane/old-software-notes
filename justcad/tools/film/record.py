#!/usr/bin/env python3
"""Record the JustCad take using its original interface on an assigned display."""

import argparse
from contextlib import contextmanager
import importlib.util
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess
from time import sleep, time
import wave

from timing import beats


def load_replay(plan):
    spec = importlib.util.spec_from_file_location("plan_replay", plan / "replay.py")
    replay = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(replay)
    return replay


@contextmanager
def guest_connection(replay, directory, pace):
    with socket.socket(socket.AF_UNIX) as connection:
        connection.settimeout(15)
        connection.connect(str(directory.resolve() / "qmp.sock"))
        with connection.makefile("rwb", buffering=0) as stream:
            stream.readline()
            guest = replay.Guest(stream, pace)
            guest.command("qmp_capabilities")
            yield guest


def align_window(display):
    windows = subprocess.check_output(["xwininfo", "-display", display, "-root", "-tree"], text=True)
    window = re.search(r'^\s*(0x[0-9a-f]+) "QEMU[^"]*":.*\s800x600[+-]', windows, re.M)
    if not window:
        raise RuntimeError("No 800-by-600 QEMU window on the assigned display")
    subprocess.run(
        ["xdotool", "windowmove", window[1], "0", "0"],
        env={**os.environ, "DISPLAY": display}, check=True,
    )


def record(guest, display, take, from_beat):
    align_window(display)
    voice_lengths = []
    sequence = beats()
    for index, _ in enumerate(sequence):
        with wave.open(str(take / "voice" / f"{index:02}.wav")) as clip:
            voice_lengths.append(clip.getnframes() / clip.getframerate())

    # The x11grab timestamps and cue marks share the wall clock. The cut
    # subtracts the first packet timestamp to recover an accurate seek offset.
    with (take / "capture.log").open("w") as log:
        source = subprocess.Popen([
            "ffmpeg", "-hide_banner", "-nostdin", "-loglevel", "warning", "-n", "-copyts",
            "-f", "x11grab", "-framerate", "30", "-draw_mouse", "0", "-video_size", "800x574",
            "-i", display + ".0+0,0", "-fps_mode", "passthrough", "-threads", "2",
            "-c:v", "ffv1", take / "take.mkv",
        ], stderr=log)
        try:
            sleep(2)
            results = {}
            shots = take / "shots"
            shots.mkdir(exist_ok=True)
            order = [*range(from_beat, len(voice_lengths)), 0, 1, 2]
            for index in order:
                if source.poll() is not None:
                    raise RuntimeError("Capture process stopped. See capture.log.")
                beat = sequence[index]
                print(f"{index:02} {beat.section}: {beat.line}", flush=True)
                start = time()
                sleep(0.55)
                guest.actions(beat.actions)
                action_end = time()
                end = max(start + voice_lengths[index] + 1.65, action_end + 1.45)
                if index == len(voice_lengths) - 1:
                    end += 1.1
                sleep(max(0, end - time()))
                results[index] = {"start": start, "action_end": action_end, "end": end}
                (take / "timings.json").write_text(json.dumps(results, indent=2) + "\n")
                if index in (10, 12, 14, 16, 18, 21, 22, 24, 26, 29, 33, 35, 36):
                    guest.screen().save(shots / f"{index:02}.png")
        finally:
            if source.poll() is None:
                source.send_signal(signal.SIGINT)
            source.wait(timeout=20)
        if source.returncode not in (0, 255):
            raise RuntimeError(f"Capture stopped with exit code {source.returncode}")


def save_exports(guest, replay, take):
    shots = take / "shots"
    guest.pace = 1
    guest.screen().save(shots / "winder-jcd-reopened.png")

    guest.actions(
        "652,134 693,62 11,108 ~0.65 623,545 ~0.75 "
        "124,27 148,195 ~1.2 508,470 ~1.2"
    )
    guest.screen().save(shots / "export-dxf.png")
    guest.actions("""
        652,134 652,62 370,190 370,457 23,222 23,422 558,222 558,422
        90,324 491,324 289,225 290,27 293,98 ~0.6 =Winder !ret
        529,86 23,457 290,28 292,151 ~0.55 665,286 ~0.9 508,470 ~1.0
    """)
    guest.screen().save(shots / "save-associate.png")
    guest.pause(7)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("take", type=Path)
    parser.add_argument("display", type=int)
    parser.add_argument("live_iso", type=Path)
    parser.add_argument("--rehearse", action="store_true")
    parser.add_argument("--pickup-save", action="store_true", help="record the ending from the completed drawing")
    args = parser.parse_args()
    repo, take = args.repo.resolve(), args.take.resolve()
    plan = repo / "programs/justcad/new/film/plan"
    replay = load_replay(plan)
    take.mkdir(parents=True, exist_ok=True)
    (take / "shots").mkdir(exist_ok=True)
    directory = take / "guest"
    with (take / "guest.log").open("w") as log:
        launcher = subprocess.Popen(
            [plan / "run-guest.sh", directory, str(args.display), args.live_iso.resolve()],
            stdout=log, stderr=subprocess.STDOUT,
        )
        try:
            for _ in range(100):
                if (directory / "qmp.sock").is_socket():
                    break
                if launcher.poll() is not None:
                    raise RuntimeError("Guest launcher exited. See guest.log.")
                sleep(0.2)
            else:
                raise RuntimeError("Guest did not open its QMP socket.")
            with guest_connection(replay, directory, 1) as guest:
                try:
                    guest.boot()
                    boot = guest.screen()
                    boot.save(take / "shots" / "boot.png")
                    if boot.getpixel((15, 115)) != (0, 0, 0):
                        raise RuntimeError("JustCad's black canvas did not appear after boot.")
                    if args.rehearse:
                        for name in replay.DRAWING:
                            guest.actions(replay.SCENES[name])
                            guest.screen().save(take / "shots" / f"{name}.png")
                    else:

                        from_beat = 3
                        if args.pickup_save:
                            for name in replay.DRAWING[:replay.DRAWING.index("save")]:
                                guest.actions(replay.SCENES[name])
                            guest.screen().save(take / "shots" / "before-save.png")
                            from_beat = next(i for i, beat in enumerate(beats()) if beat.section == "Save and check")
                        guest.pace = 1.4
                        record(guest, f":{args.display}", take, from_beat)
                    save_exports(guest, replay, take)
                finally:
                    guest.command("quit")
            launcher.wait(timeout=15)
        finally:
            if launcher.poll() is None:
                launcher.terminate()
                launcher.wait(timeout=10)


if __name__ == "__main__":
    main()
