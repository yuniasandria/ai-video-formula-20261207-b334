#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- batch 334 (v2).

Writes the winning formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
Pure stdlib Python, deterministic, no network, no subprocess.

Winner: candidate B (994 chars) -- chosen from 3 fresh variants by internal
judging on the competition's own judge criteria (full formula first, then
character lock, sound lock, quality lock, repeatability). Round 1 vs v1:
B 1.65/2.0 (A 1.50, C 1.45). Final Best-of-10 vs v1: B wins 7/10, 0 losses,
3 calls no-verdict; margins on wins 2-4. Judges: glm-5.3-flash (the
competition's judge model), DeepSeek-V4.1-Flash, MiniMax-M3.1-Flash, kimi-k3
via the hcnsec gateway. Full verdict log: b334-judge.jsonl.

Formula: the rerun-tomorrow freeze file (character sheet + ref image +
seed 42 + style + sound + named LUT) that a creator reopens daily, changing
only action/place; full copy-paste per-scene prompts for Milo the Orange Cat
and the Rain Lantern; a 72bpm piano motif; a drift check; last-frame carry-over.
"""
import os
import sys

FORMULA = (
    "RERUN-TOMORROW FORMULA v2 - Milo. FREEZE FILE (write once): sheet "
    "'Milo, small orange tabby, big green eyes, blue knitted scarf'; ref "
    "front/side; seed 42; style 'Pixar-style 3D, 9:16, 24fps, soft warm "
    "light, motion 5'; sound 'rain -18dB, piano -24dB, Milo warm meow, one "
    "voice per character, 72bpm 4-bar piano motif loop'; LUT 'Warm Lantern'. "
    "TEMPLATE: '[SHEET] [ACTION] [PLACE], [STYLE], seed 42, ref attached.' "
    "SCENE PROMPTS (full, copy-paste): S1 '[SHEET] walks alone through "
    "gentle rain, lantern unlit, dark street, slow dolly-in.' S2 '[SHEET] "
    "holds lantern as it lights warm gold, rain turns to sparkles, static "
    "shot.' S3 '[SHEET] shares the light with friends under one big "
    "umbrella, slow pan.' STEPS: 1 open freeze file, change only "
    "ACTION/PLACE. 2 gen 5s clips. 3 same voices + mix. 4 same LUT, export "
    "1080x1920. TOOLS: Midjourney, Runway Gen-4, ElevenLabs, CapCut. CARRY: "
    "next scene starts from the previous last frame. CHECK: face, voice, LUT "
    "identical - re-gen the scene that drifts."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("ENTRY_OUT")
        or "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA
    if not (1 <= len(text) <= 1000):
        print(f"formula length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
