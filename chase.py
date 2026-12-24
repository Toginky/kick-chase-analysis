"""Find kick chases in 10 Hz speed and score each against the player's own best."""
import numpy as np

HZ = 10


def simulate_player(best, tau, fade, rng, chases=8):
    """Made-up drill: walk, chase, slow down, walk back."""
    parts = []
    for i in range(chases):
        top = best * np.clip(rng.uniform(.84, .94) - fade * i + rng.normal(0, .012), 0, 1)
        t = np.arange(55) / HZ
        run = top * (1 - np.exp(-t / tau))
        parts += [np.full(250, 1.2), run, np.linspace(run[-1], 1.2, 30)]
    v = np.concatenate(parts + [np.full(100, 1.2)])
    return np.clip(v + rng.normal(0, .06, len(v)), 0, None)


def find_chases(v, best, start=2.0, min_share=0.5, min_seconds=2.5):
    """(start, end) of every run above start m/s that is long and fast enough."""
    up = np.concatenate(([0], (v > start).astype(int), [0]))
    edges = np.flatnonzero(np.diff(up))
    return [(a, b) for a, b in zip(edges[::2], edges[1::2])
            if (b - a) / HZ >= min_seconds and v[a:b].max() >= min_share * best]


def score(v, best, line=0.8):
    out = []
    for a, b in find_chases(v, best):
        smooth = np.convolve(v[a:b], np.ones(3) / 3, mode="valid")
        hit = np.flatnonzero(smooth >= line * best)
        out.append({"percent": smooth.max() / best * 100, "to_line": hit[0] / HZ if len(hit) else None})
    return out


def fade_per_chase(scores):
    """Points of top speed lost with each extra chase."""
    p = [s["percent"] for s in scores]
    return float(-np.polyfit(np.arange(len(p)), p, 1)[0]) if len(p) > 2 else float("nan")
