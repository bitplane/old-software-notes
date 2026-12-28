"""Read the narration, replay cues and cut framing for each beat."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Beat:
    section: str
    line: str
    actions: str
    closeup: tuple[int, ...]


def beats():
    script = Path(__file__).with_name("script.tsv")
    result = []
    for line in script.read_text().splitlines():
        if not line or line.startswith("#"):
            continue
        section, words, actions, *framing = line.split("|")
        closeup = tuple(map(int, framing[0].split(","))) if framing else ()
        result.append(Beat(section, words, actions, closeup))
    return result
