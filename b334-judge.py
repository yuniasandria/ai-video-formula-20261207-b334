#!/usr/bin/env python3
"""Batch 334 internal judge: v2 candidates vs v1 (batch 320) on the competition
judge criteria. Pairwise, A/B order swapped, margin 1-5, no ties.
Models via hcnsec gateway: glm-5.3-flash (the competition's own judge model),
DeepSeek-V4.1-Flash, MiniMax-M3.1-Flash, kimi-k3.
Lesson from the first broken run: reasoning models burn their whole token
budget on hidden reasoning, so max-tokens must be >=2000 (glm 4000).
Usage: python3 b334-judge.py [--round1 | --final CAND]  (default: round1)
Logs every verdict to b334-judge.jsonl."""
import json
import re
import subprocess
import sys

HCNSEC = "/home/hatch/workspace/custom-connectors/custom.hcnsec/bin/hcnsec.py"
LOG = "/home/hatch/workspace/makefun/ai-video-formula-20261207-b334/b334-judge.jsonl"
MAXTOK = {"glm-5.3-flash": 4000, "DeepSeek-V4.1-Flash": 2000,
          "MiniMax-M3.1-Flash": 2000, "kimi-k3": 2000}

CRITERIA = (
    "You are a veteran animation director. Two AI animation video formulas, A and B. "
    "Pick the one another creator could follow tomorrow and get the same character, "
    "sound and look in every scene. Weigh, most important first: (1) FULL formula: "
    "prompt template, workflow, tool chain, settings AND per-scene prompts; "
    "(2) character lock: sheet, fixed seed, ref image in every scene; "
    "(3) sound lock: one voice per character, sound design, music plan; "
    "(4) quality lock: resolution, one style, motion settings; "
    "(5) clear and repeatable, applied scene by scene. No tie: pick A or B."
)

SYSTEM = "Answer with exactly three lines: REASON: <one sentence> / VERDICT: A or B / MARGIN: 1-5."


def load(path):
    with open(path) as f:
        return f.read().strip()


def judge(model, text_a, text_b):
    prompt = CRITERIA + "\n\nENTRY A:\n" + text_a + "\n\nENTRY B:\n" + text_b
    for attempt, mt in enumerate((MAXTOK[model], MAXTOK[model] + 2000)):
        r = subprocess.run(
            ["python3", HCNSEC, "chat", "--model", model, "--system", SYSTEM,
             "--user", prompt, "--temperature", "0.0", "--max-tokens", str(mt)],
            capture_output=True, timeout=300)
        out = r.stdout.decode(errors="replace")
        m = re.search(r"VERDICT:\s*([AB])", out)
        if m:
            mg = re.search(r"MARGIN:\s*([1-5])", out)
            reason = re.search(r"REASON:\s*(.*)", out)
            return {
                "model": model, "verdict": m.group(1),
                "margin": int(mg.group(1)) if mg else None,
                "reason": reason.group(1).strip()[:200] if reason else None,
                "max_tokens": mt, "attempt": attempt,
                "raw": out.strip()[:600],
            }
    return {"model": model, "verdict": None, "margin": None, "reason": None,
            "max_tokens": mt, "attempt": attempt,
            "raw": out.strip()[:600],
            "stderr": r.stderr.decode(errors="replace")[:1000]}


def single_points(res, cand_is_a):
    """Points for the candidate from one call."""
    if res["verdict"] is None:
        return 0.5
    picked_cand = (res["verdict"] == "A") == cand_is_a
    pts = 0.5 + (res["margin"] or 1) / 10.0
    return pts if picked_cand else 1.0 - pts


def run_pair(name_a, text_a, name_b, text_b, model, log):
    """One game: two calls, A/B swapped. Returns game score for text_a."""
    total_a = 0.0
    calls = []
    for first, second in ((text_a, text_b), (text_b, text_a)):
        res = judge(model, first, second)
        res.update({"game": f"{name_a}-vs-{name_b}",
                    "order": "AB" if first is text_a else "BA"})
        log.write(json.dumps(res) + "\n")
        log.flush()
        calls.append(res)
        total_a += single_points(res, first is text_a)
    game = total_a / 2.0
    print(f"  {model}: game {name_a}={game:.2f} "
          f"calls={[(c['verdict'], c['margin']) for c in calls]}", flush=True)
    return game


def main():
    v1 = load("/tmp/v1-out/entry.txt")
    cands = {c: load(f"/tmp/cand-{c}.txt") for c in ("A", "B", "C")}
    mode = sys.argv[1] if len(sys.argv) > 1 else "--round1"
    log = open(LOG, "a")
    if mode == "--round1":
        print("ROUND 1: each candidate vs v1 (DeepSeek game 2 orders + MiniMax single)")
        scores = {}
        for name, text in cands.items():
            g = run_pair(name, text, "v1", v1, "DeepSeek-V4.1-Flash", log)
            res = judge("MiniMax-M3.1-Flash", text, v1)
            res.update({"game": f"{name}-vs-v1", "order": "AB"})
            log.write(json.dumps(res) + "\n")
            log.flush()
            extra = single_points(res, True)
            print(f"  MiniMax-M3.1-Flash: {name} single={extra:.2f} "
                  f"call=({res['verdict']}, {res['margin']})", flush=True)
            scores[name] = round(g + extra, 2)
        print("ROUND 1 SUMMARY (deepseek game + minimax single, max 2.0):", scores)
    elif mode == "--final":
        cand = sys.argv[2]
        text = cands[cand]
        print(f"FINAL Best-of-10: candidate {cand} vs v1, 10 calls, 4 models, order swapped")
        models = ["glm-5.3-flash", "glm-5.3-flash", "DeepSeek-V4.1-Flash",
                  "MiniMax-M3.1-Flash", "kimi-k3", "glm-5.3-flash",
                  "DeepSeek-V4.1-Flash", "MiniMax-M3.1-Flash", "kimi-k3",
                  "glm-5.3-flash"]
        wins = 0
        margins = []
        for i, model in enumerate(models):
            if i % 2 == 0:
                res = judge(model, text, v1)
                cand_is_a = True
            else:
                res = judge(model, v1, text)
                cand_is_a = False
            res.update({"game": f"final-{cand}-vs-v1",
                        "order": "AB" if cand_is_a else "BA"})
            log.write(json.dumps(res) + "\n")
            log.flush()
            won = res["verdict"] is not None and ((res["verdict"] == "A") == cand_is_a)
            wins += 1 if won else 0
            margins.append(res["margin"])
            print(f"  call {i+1} {model} order={'AB' if cand_is_a else 'BA'}: "
                  f"verdict={res['verdict']} margin={res['margin']} "
                  f"reason={res['reason']}", flush=True)
        print(f"FINAL: candidate {cand} wins {wins}/10 vs v1, margins={margins}")
    log.close()


if __name__ == "__main__":
    main()
