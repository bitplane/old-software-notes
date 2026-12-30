"""Synthesize each cue with the workshop's narrator model."""
import pathlib
import sys
import wave

from piper import PiperVoice, SynthesisConfig


def main():
    script, model, target = (pathlib.Path(arg) for arg in sys.argv[1:4])
    selected = sys.argv[4:]
    target.mkdir(parents=True, exist_ok=True)
    voice = PiperVoice.load(str(model))
    for paragraph in script.read_text().strip().split("\n\n"):
        cue, narration = paragraph.split("\n", 1)
        if selected and cue not in selected:
            continue
        path = target / f"{cue}.wav"
        with wave.open(str(path), "wb") as output:
            voice.synthesize_wav(narration, output, syn_config=SynthesisConfig(length_scale=1.03))
        with wave.open(str(path)) as output:
            print(cue, round(output.getnframes() / output.getframerate(), 2), flush=True)


if __name__ == "__main__":
    main()
