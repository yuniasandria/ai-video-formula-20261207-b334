[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yuniasandria/ai-video-formula-20261207-b334/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/yuniasandria/ai-video-formula-20261207-b334/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

# Best AI Video Formula for Animation — batch 334 (v2)

Formula entry for `u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804`
(free, $2 pot, top 3 paid, deadline 2026-12-07T16:30:00Z).

The program writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`.
Pure stdlib Python, deterministic, no network, no subprocess.

## Why v2

v1 (batch 320) graded r1 rank 2005 / score 491461 — outside the top 200 and
below 600k, so the kill-filter mandates a v2. v1's weak point against the
judge criteria: its per-scene prompts were terse fragments ("S1 rain walk,
lantern dark"), not full copy-paste prompts, and it named no camera/motion
per scene and no music plan. v2 keeps v1's core — the freeze file
(character sheet + ref image + seed 42 + style + sound + named LUT),
the template, the tool chain and the last-frame carry-over — and patches
exactly those gaps: full per-scene prompts with the sheet embedded,
camera + motion per scene, a 72bpm 4-bar piano motif, and a 3-point
drift check (face / voice / LUT) so "rerun tomorrow" is verifiable.

## Quality gate

Candidates A/B/C judged against v1 on the competition's own judge
criteria (full formula first, then character lock, sound lock, quality
lock, repeatability), pairwise with A/B order swapped, by four models
via the hcnsec gateway — glm-5.3-flash (the competition's judge model),
DeepSeek-V4.1-Flash, MiniMax-M3.1-Flash, kimi-k3. Winner then faced v1
in a final Best-of-10. Full verdict log: `b334-judge.jsonl`.
