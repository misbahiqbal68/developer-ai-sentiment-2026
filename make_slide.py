"""Build the one-page findings slide from output/results.json."""
import json
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).parent
R = json.loads((ROOT / "output" / "results.json").read_text(encoding="utf-8"))
TEXT = json.loads((ROOT / "slide_text.json").read_text(encoding="utf-8"))
G, M, O = "Approved tools + guidance", "Measured or evaluated", "Optional"
INK, MUTED, ACCENT, WARN, GREY = "#16202c", "#55616f", "#0b6e69", "#b4531f", "#b9c2cb"
plt.rcParams.update({"font.family": ["Segoe UI", "DejaVu Sans"], "text.color": INK, "pdf.fonttype": 42})

fig = plt.figure(figsize=(13.333, 7.5), facecolor="white")
fig.text(.045, .935, textwrap.fill(TEXT["title"], 68), fontsize=25, weight="bold", va="top", linespacing=1.15)

ax = fig.add_axes([.235, .27, .30, .42])
fig.text(.045, .745, "Share with a favorable attitude to AI tools, by employer's approach to AI", fontsize=13, weight="bold")
rows = sorted(R["favorable"].items(), key=lambda kv: kv[1]["pct"])
for i, (name, r) in enumerate(rows):
    ax.barh(i, r["pct"], height=.62, color={G: ACCENT, M: WARN}.get(name, GREY))
    ax.text(r["pct"] + 1.2, i, f"{r['pct']:.0f}%", va="center", fontsize=14, weight="bold")
ax.set_yticks(range(len(rows)), [f"{n}\n(n={r['n']:,})" for n, r in rows], fontsize=11.5, color=INK)
ax.set_xlim(0, 80)
ax.set_xticks([])
ax.tick_params(length=0)
ax.spines[:].set_visible(False)

fav, use, daily = R["favorable"], R["daily_use"], R["favorable_among_daily"]
findings = [
    (f"{fav[G]['pct']:.0f}% vs {fav[M]['pct']:.0f}% favorable",
     "Developers given approved tools and guidance, against those whose AI use is measured or evaluated."),
    (f"{use[M]['pct']:.0f}% vs {use[G]['pct']:.0f}% use a coding assistant daily",
     f"Measured workplaces have the most daily use (n={use[M]['n']:,}), against guided ones (n={use[G]['n']:,}). More use is not more liking."),
    (f"{daily[G]['pct']:.0f}% vs {daily[M]['pct']:.0f}% among daily users",
     f"Comparing only daily users, guided developers (n={daily[G]['n']:,}) are still more favorable than measured ones (n={daily[M]['n']:,})."),
]
y = .745
for head, body in findings:
    fig.text(.60, y, head, fontsize=16, weight="bold", color=ACCENT, va="center")
    fig.text(.60, y - .03, textwrap.fill(body, 58), fontsize=12, color=INK, va="top", linespacing=1.3)
    y -= .158

fig.add_artist(plt.Rectangle((.045, .125), .91, .105, color="#e8f2f1", transform=fig.transFigure, zorder=-1))
fig.text(.06, .1775, "Recommendation", fontsize=14, weight="bold", color=ACCENT, va="center")
fig.text(.20, .1775, textwrap.fill(TEXT["recommendation"], 105), fontsize=13.5, va="center", linespacing=1.3)
note = ("Source: Stack Overflow Developer Survey 2026 (ODbL). Shares of respondents who answered the questions shown; unweighted. The survey is "
        "self-selected, not a random sample of developers. It shows that these things go together, not that policy causes attitude.")
fig.text(.045, .085, textwrap.fill(note, 170), fontsize=10, color=MUTED, va="top", linespacing=1.35)
for ext in ("pdf", "png"):
    fig.savefig(ROOT / "output" / f"findings_slide.{ext}", dpi=150)
