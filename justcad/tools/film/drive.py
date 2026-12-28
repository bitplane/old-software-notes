#!/usr/bin/env python3
"""Send replay actions to the private JustCad guest and optionally save a still."""

import argparse
from pathlib import Path

from record import guest_connection, load_replay


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("guest", type=Path)
    parser.add_argument("actions")
    parser.add_argument("--shot", type=Path)
    parser.add_argument("--pace", type=float, default=1)
    args = parser.parse_args()
    replay = load_replay(args.repo / "programs/justcad/new/film/plan")
    with guest_connection(replay, args.guest, args.pace) as guest:
        guest.actions(args.actions)
        if args.shot:
            guest.screen().save(args.shot)


if __name__ == "__main__":
    main()
