#!/usr/bin/env python3
"""Best AI Video Formula for Animation - Lock Character, Sound & Quality.

Writes the formula entry to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-1000 characters.
"""

import os

ENTRY = """LOCK-3: one character, one sound, one look.
TEMPLATE: [CHAR] + [ACTION] + [SETTING] + [LIGHT] + [STYLE] + [CAMERA]. Seed 4177, ref milo.png, every prompt.
CHAR: Milo, small orange tabby, big green eyes, blue knitted scarf, round face. Same 12-word block, verbatim, all scenes.
TOOLS: Kling 2.1 video, ElevenLabs voice, Suno score, CapCut edit.
WORKFLOW: 1 lock sheet+seed+ref. 2 write 3 prompts. 3 gen 5s clips, 24fps. 4 keep best take. 5 grade+mix+export.
SOUND: Milo = one ElevenLabs voice, stability 0.5, pitch +2, same take reused. Rain bed -18dB, piano 72bpm C major, one 8-bar loop, all scenes.
QUALITY: 9:16 1080x1920, 24fps, Pixar-style 3D, soft warm light, slow moves, no shake.
S1: Milo walks alone in gentle rain, lantern unlit, slow push-in.
S2: lantern lights warm gold, rain turns to sparkles, slow orbit.
S3: Milo shares the light with friends under one big umbrella, wide static.
CARRY-OVER: each clip ends on the next scene's first frame; same seed, ref, voice, LUT."""

MAX_CHARS = 1000


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is 1-1000"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
