"""Decide the rounds following HYPOTHESES.md. Usage: python run_tests.py daily.csv results.json"""
import json, sys
import numpy as np
import pandas as pd

N_PERM, SEED = 20000, 210
ROUNDS = {  # name: (column, does a higher value win?)
    "Sleep": ("bedtime_h", False), "Movement": ("steps", True), "Music": ("artists_per_10", True),
    "Night screen": ("videos_night", False), "Day screen": ("videos_day", False)}


def cliffs_delta(a, b):
    """P(a > b) - P(a < b): from -1 to 1, 0 means no difference."""
    b = np.sort(b)
    return (np.searchsorted(b, a, "left").sum() - (len(b) - np.searchsorted(b, a, "right")).sum()) / (len(a) * len(b))


def effect(x, we, first, sleep):
    """5:2 weighted Cliff's delta of the first group against the second."""
    if sleep:  # irregularity: distance from the group's own median bedtime
        x = np.where(first, np.abs(x - np.median(x[first])), np.abs(x - np.median(x[~first])))
    parts = [cliffs_delta(x[first & m], x[~first & m]) for m in (~we, we)]
    return (5 * parts[0] + 2 * parts[1]) / 7


def compare(df, col, one, two, rng):
    d = df[df.period.isin([one, two]) & df[col].notna()]
    x, we = d[col].to_numpy(float), (d.date.dt.dayofweek >= 5).to_numpy()
    first, sleep = (d.period == one).to_numpy(), col == "bedtime_h"
    block = d.period + d.date.dt.to_period("W-SUN").astype(str)
    codes, names = pd.factorize(block)
    label = np.array([n.startswith(one) for n in names])
    obs = effect(x, we, first, sleep)
    hits = done = 0
    while done < N_PERM:
        g = rng.permutation(label)[codes]
        if min((g & we).sum(), (g & ~we).sum(), (~g & we).sum(), (~g & ~we).sum()) == 0:
            continue
        hits += abs(effect(x, we, g, sleep)) >= abs(obs) - 1e-12
        done += 1
    v = lambda m: x[m] if not sleep else np.abs(x[m] - np.median(x[m]))
    return {"delta": round(float(obs), 3), "p": (hits + 1) / (N_PERM + 1), "n": [int(first.sum()), int((~first).sum())],
            "median": [round(float(np.median(v(first))), 2), round(float(np.median(v(~first))), 2)],
            "mean": [round(float(v(first).mean()), 2), round(float(v(~first).mean()), 2)]}


def holm(ps):
    order, out, worst = np.argsort(ps), [0.0] * len(ps), 0
    for rank, i in enumerate(order):
        worst = max(worst, min(1, ps[i] * (len(ps) - rank)))
        out[i] = worst
    return out


def family(df, one, two, rng):
    res = {r: compare(df, c, one, two, rng) for r, (c, _) in ROUNDS.items()}
    for (r, v), q in zip(res.items(), holm([v["p"] for v in res.values()])):
        v["p_holm"] = q
        clear = q < 0.05 and abs(v["delta"]) >= 0.147
        v["winner"] = (one if (v["delta"] > 0) == ROUNDS[r][1] else two) if clear else "Draw"
    return res


if __name__ == "__main__":
    df = pd.read_csv(sys.argv[1], parse_dates=["date"])
    rng = np.random.default_rng(SEED)
    out = {f"{a} vs {b}": family(df, a, b, rng) for a, b in
           [("Intern", "Student"), ("Intern", "Holiday"), ("Rematch", "Student"), ("Rematch", "Intern")]}
    # Bonus round: found after looking at the data, so it is exploratory and not part of the score.
    df["bedtime_level"] = df["bedtime_h"]
    bonus = {f"{a} vs {b}": compare(df, "bedtime_level", a, b, rng) for a, b in
             [("Intern", "Student"), ("Intern", "Holiday"), ("Rematch", "Intern"), ("Rematch", "Student")]}
    json.dump({**out, "Bonus (exploratory, uncorrected): earlier bedtime": bonus}, open(sys.argv[2], "w"), indent=1)
    print("\nBonus, exploratory:", *(f"{k}: delta {v['delta']:+.2f} p {v['p']:.4f}" for k, v in bonus.items()), sep="\n  ")
    for k, fam in out.items():
        print("\n" + k)
        for r, v in fam.items():
            print(f"  {r:13} median {v['median']} mean {v['mean']} n {v['n']} delta {v['delta']:+.2f} p {v['p']:.4f} holm {v['p_holm']:.4f} -> {v['winner']}")
