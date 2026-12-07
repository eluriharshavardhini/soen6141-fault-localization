"""Regenerate paper/figures/top1.pdf from results/analysis.json (no model calls)."""
import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[1]
# Values from results/analysis.md (function-level Top-1, 63 bugs)
methods = ["Baseline", "Ablation\n(vote only)", "T1\ncontext", "T2\ninspect", "T3\nvote"]
qwen   = [31.7, 34.9, 47.6, 50.8, 54.0]
gptoss = [23.8, 25.4, 39.7, 42.9, 47.6]
bm25 = 15.9

plt.rcParams.update({"font.family": "serif", "font.size": 7.5, "axes.linewidth": 0.6,
                     "pdf.fonttype": 42})
fig, ax = plt.subplots(figsize=(3.4, 2.05))
x = range(len(methods)); w = 0.38
b1 = ax.bar([i - w/2 - 0.01 for i in x], qwen, w, color="#257de0", label="Qwen3.8-27B", zorder=3)
b2 = ax.bar([i + w/2 + 0.01 for i in x], gptoss, w, color="#f47230", label="gpt-oss-20b",
            hatch="////", edgecolor="white", linewidth=0, zorder=3)
for bars in (b1, b2):
    for r in bars:
        ax.text(r.get_x() + r.get_width()/2, r.get_height() + 1, f"{r.get_height():.0f}",
                ha="center", va="bottom", fontsize=6.5, color="#333333")
ax.axhline(bm25, color="#777777", lw=1, ls="--", zorder=2, label="Trace+BM25, no LLM")
ax.set_xticks(list(x)); ax.set_xticklabels(methods)
ax.set_ylabel("Function Top-1 (%)"); ax.set_ylim(0, 62)
ax.yaxis.grid(True, color="#e5e5e5", lw=0.5, zorder=0); ax.set_axisbelow(True)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.tick_params(length=2)
ax.tick_params(axis="x", labelsize=6.5)
fig.tight_layout(pad=0.3, rect=(0, 0, 1, 0.9))
h, l = ax.get_legend_handles_labels()
fig.legend(h[1:] + h[:1], l[1:] + l[:1], frameon=False, loc="upper center", fontsize=6.5, ncol=3, handlelength=1.4, columnspacing=1.0)
out = ROOT / "paper" / "figures" / "top1.pdf"
fig.savefig(out); fig.savefig(out.with_suffix(".png"), dpi=200)
print("wrote", out)
