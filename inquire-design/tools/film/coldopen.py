#!/usr/bin/env python3
"""the lines before the program is introduced; writes cold.json"""
import hashlib, json, os, wave
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = []
def say(t):
    v = hashlib.md5(t.encode()).hexdigest()[:10]
    with wave.open(f"{H}/voice/{v}.wav") as w: out.append([v, round(w.getnframes() / w.getframerate(), 3), t])
if __name__ == "__main__":
    say("The ice storm dropped a limb on my front gate, and broke the knob clean off of one post. The other post still has its knob, and it looks lopsided.")
    say("I aim to turn a new one. Before I cut any wood, I want to see it whole, and know what size block each piece comes out of.")
    json.dump(out, open(H + "/cold.json", "w"))
