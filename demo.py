"""python demo.py: score a made-up squad's chases and draw the page."""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from chase import fade_per_chase, score, simulate_player

rng = np.random.default_rng(5)
squad = {}
for i in range(12):
    best = rng.uniform(8.2, 9.8)
    squad[f"Player {i + 1:02d}"] = score(simulate_player(best, rng.uniform(.9, 1.4), rng.uniform(0, .03), rng), best)
order = sorted(squad, key=lambda k: np.mean([s["percent"] for s in squad[k]]))
every = [s["percent"] for r in squad.values() for s in r]
hit = np.mean(np.array(every) >= 80) * 100

fig, ax = plt.subplots(figsize=(11, 5.6))
for y, k in enumerate(order):
    for s in squad[k]:
        p = s["percent"]
        ax.scatter(p, y, s=70, color="#1456b8" if p >= 80 else "#9db3a5" if p >= 70 else "#d43a12", alpha=.85, zorder=3)
    f = fade_per_chase(squad[k])
    ax.text(100.5, y, f"{f:+.1f}".replace("+", "−") if f > 0.05 else "holds", va="center", weight="bold", color="#d43a12" if f > 1.5 else "#10241a")
ax.axvline(80, color="#10241a", lw=2)
ax.axvline(70, color="#10241a", lw=1.5, ls=":")
ax.text(100.5, len(order) - .2, "Lost per chase", size=9)
ax.set_yticks(range(len(order)), order)
ax.set(xlim=(55, 100), xlabel="Best speed in the chase (% of own top speed)")
ax.set_title(f"{hit:.0f}% of chases reached 80% of the player's own best", loc="left", weight="bold", size=14)
ax.tick_params(length=0)
ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.savefig("chases.png", dpi=130, bbox_inches="tight")
print(f"{len(every)} chases, {hit:.0f}% reached 80%")
