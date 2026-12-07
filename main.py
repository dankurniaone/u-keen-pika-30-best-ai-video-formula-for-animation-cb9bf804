import os

ENTRY = """LOCK-3 FORMULA: one sheet, one seed, one voice, one style, every scene.
CHARACTER: orange tabby, green eyes, blue knitted scarf. Seed 4177. Ref image in every scene, img2img 0.35.
SOUND: Milo's voice = clone "Milo-warm", stability 0.6. Rain loop, one SFX library. Solo piano 72 BPM, same track all scenes.
QUALITY: 9:16, 24fps, Pixar 3D, warm light. Motion: slow push-in only, 0.3, no mid-shot cuts.
TOOLS: Kling for video, ElevenLabs for voice, CapCut to assemble.
WORKFLOW: sheet+seed+ref, scene prompt, generate, check 3 locks, fix or reshoot.
MILO: S1 rain walk, lantern unlit. S2 lantern gold, rain turns to sparkles. S3 friends under one umbrella. Same seed, ref, voice each scene.
PROOF 2: Pip the bluebird loses a feather. Same 5 steps, new sheet: bluebird, seed 9021, voice "Pip-bright". Locks hold.
FAILS: face drifts, re-inject ref at 0.25. Voice wobbles, re-clone from the same 30s sample. Flicker, motion 0.3 and lock the camera. Carry: last frame of scene N opens scene N+1."""


def main():
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, gate is 1-1000"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
