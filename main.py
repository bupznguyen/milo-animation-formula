#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked formula to entry.txt."""
import os

ENTRY = """MILO FORMULA - Scene-Locked Animation
LOCK (verbatim every scene): Milo, orange tabby, white chest and paws, amber eyes, pink nose, striped tail, left-ear tuft, body 1.6 head-lengths; never redraw, never reword.
TEMPLATE: [LOCK]+[action]+[camera]+[light]+[sound]+[motion 24fps, 0.8s ease].
SCENES: 1 Rainy street: Milo under awning, rain streaks, lantern unlit. 2 First glow: lantern ignites, warm pool on cobbles. 3 Lantern walk: Milo carries lantern, glow follows, puddles reflect. 4 Storm peak: wind bends rain, glow steadies, Milo shelters lantern. 5 Dawn calm: rain stops, lantern dims, Milo sleeps beside it.
SOUND: rain bed -18dB loop, lantern hum 220Hz sine -24dB, piano 72bpm same motif, soft narrator.
WORKFLOW: ref still Milo seed 4217>image-to-video per scene, 24fps, 1280x720, cfg 7, steps 28, motion 0.6>QC frame1 vs ref SSIM>=0.92>DaVinci grade teal-amber, -16 LUFS.
LOOK: warm lantern vs rain blue; 35mm eye-level slow push-in; amber #FFB347 vs slate #3A4A5A."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
