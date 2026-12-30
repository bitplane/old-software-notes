#!/usr/bin/env python3
"""Render the scene script with the same model and settings as shared/voice/speak."""
from pathlib import Path
import sys
import wave

import onnxruntime as ort
from piper import PiperVoice, SynthesisConfig

film = Path(__file__).resolve().parent.parent
voice = film.parents[3] / "shared/voice/engine"
destination = Path(sys.argv[1])
destination.mkdir(parents=True, exist_ok=True)

# Keep the internal model pool small on the shared workshop machine.
options = ort.SessionOptions()
options.intra_op_num_threads = 2
options.inter_op_num_threads = 1
model_path = voice / "narrator.onnx"
model = PiperVoice.load(model_path)
model.session = ort.InferenceSession(model_path, sess_options=options, providers=["CPUExecutionProvider"])

for line in (film / "plan/script.tsv").read_text().splitlines():
    scene, narration = line.split("\t", 1)
    output = destination / f"{scene}.wav"
    with wave.open(str(output), "wb") as wav:
        model.synthesize_wav(narration, wav, syn_config=SynthesisConfig(length_scale=1.0))
    with wave.open(str(output)) as wav:
        print(f"{scene}\t{wav.getnframes() / wav.getframerate():.2f}", flush=True)
