"""Recreate Figure 7 from the exported unified classification results.
Usage: python plot_Fig7_paired_comparison.py unified_results.zip
"""
import sys
from pathlib import Path
from zipfile import ZipFile
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import binomtest

source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("unified_results.zip")
with ZipFile(source) as archive:
    def read(name, **kw):
        matches = [n for n in archive.namelist() if n.rsplit("/", 1)[-1] == name]
        if len(matches) != 1:
            raise ValueError(f"Expected one {name} in archive")
        return pd.read_csv(archive.open(matches[0]), **kw)
    summary = read("summary_metrics.csv", header=[0, 1], index_col=[0, 1])
    predictions = read("paired_tree_predictions.csv")

models = ["Random Forest", "SVM", "Logistic Regression", "Gradient Boosting"]
short = ["RF", "SVM", "LR", "GB"]
x = np.arange(len(models))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                     "pdf.fonttype": 42, "axes.spines.top": False,
                     "axes.spines.right": False})
fig = plt.figure(figsize=(8.6, 6.7), layout="constrained")
gs = fig.add_gridspec(2, 2, height_ratios=[1, 1.05])
axes = [fig.add_subplot(gs[0,0]), fig.add_subplot(gs[0,1]), fig.add_subplot(gs[1,:])]
blue, orange = "#4477AA", "#CC6677"
width = .34
for ax, metric, title in zip(axes[:2], ["Accuracy","F1"], ["(a) Accuracy", "(b) F1-score"]):
    for level, offset, color, label in [
        ("Leaf", -width/2, blue, "Individual leaves"),
        ("Tree", width/2, orange, "Tree descriptors")]:
        means = [summary.loc[(level,m),(metric,"mean")]*100 for m in models]
        sds = [summary.loc[(level,m),(metric,"std")]*100 for m in models]
        ax.bar(x+offset, means, width, yerr=sds, capsize=3,
               color=color, label=label, error_kw={"linewidth":1})
    ax.set_title(title, loc="left", fontweight="bold")
    ax.set_xticks(x, short)
    ax.set_ylabel("Performance (%)")
    ax.set_ylim(0,100)
    ax.set_yticks([0,20,40,60,80,100])
    ax.legend(loc="upper right", fontsize=8, frameon=False)

ax = axes[2]
leaf, tree, ps = [], [], []
for m in models:
    g = predictions[predictions.Model == m]
    assert len(g) == g.Tree_ID.nunique() == 172
    l, t = g.Leaf_prediction.eq(g.Sex), g.Tree_prediction.eq(g.Sex)
    b, c = int((l & ~t).sum()), int((~l & t).sum())
    leaf.append(l.mean()*100); tree.append(t.mean()*100)
    ps.append(binomtest(b,b+c,0.5).pvalue if b+c else 1.0)
ax.bar(x-width/2, leaf, width, color=blue, label="Leaf predictions aggregated per tree")
ax.bar(x+width/2, tree, width, color=orange, label="Tree descriptors")
for i,(l,t,p) in enumerate(zip(leaf,tree,ps)):
    h = max(l,t)+5
    ax.plot([i-width/2,i-width/2,i+width/2,i+width/2], [h-2,h,h,h-2], color="0.2", lw=1)
    ax.text(i,h+2,f"$p$ = {p:.3f}",ha="center",va="bottom",fontsize=9)
ax.set_title("(c) Paired comparison on the same 172 trees",loc="left",fontweight="bold")
ax.set_ylabel("Pooled accuracy (%)")
ax.set_xticks(x, short)
ax.set_ylim(0,100)
ax.set_yticks([0,20,40,60,80,100])
ax.legend(loc="upper center",ncol=2,frameon=False,fontsize=9)
for ax in axes:
    ax.set_axisbelow(True)
    ax.grid(axis="y",alpha=.22)
out = Path(__file__).resolve().with_name("Fig7_paired_comparison.pdf")
fig.savefig(out, bbox_inches="tight")
print(out)
