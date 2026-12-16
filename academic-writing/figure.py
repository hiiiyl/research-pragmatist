"""Render a two-series journal plot from supplied summary statistics."""
import argparse
import csv
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def read_summary(path):
    values = {}
    with open(path, encoding="utf-8-sig", newline="") as source:
        for row in csv.DictReader(source):
            key = (row["group"].strip(), row["method"].strip())
            mid, lo, hi = (float(row[k]) for k in ("estimate", "low", "high"))
            if not all(key) or key in values:
                raise ValueError(f"Empty or duplicate group/method: {key}")
            if not (0 <= lo <= mid <= hi and math.isfinite(hi)):
                raise ValueError(f"Expected finite nonnegative ordered interval: {key}")
            values[key] = mid, lo, hi
    groups = list(dict.fromkeys(g for g, m in values))
    methods = list(dict.fromkeys(m for g, m in values))
    if len(methods) != 2 or len(values) != 2 * len(groups):
        raise ValueError("Supply both methods for each group")
    return groups, methods, values


def render(args):
    groups, methods, values = read_summary(args.csv)
    plt.rcParams.update({"font.size": 9, "axes.linewidth": .7,
                         "pdf.fonttype": 42, "svg.fonttype": "none",
                         "hatch.linewidth": .4})
    fig, ax = plt.subplots(figsize=(min(6.9, max(3.5, 1.2 * len(groups))), 2.7),
                           constrained_layout=True)
    for i, method in enumerate(methods):
        x = [j + (i - .5) * .37 for j in range(len(groups))]
        data = [values[g, method] for g in groups]
        ax.bar(x, [v for v, l, h in data], width=.34, label=method,
               color=["#477CA6", "#EDAA70"][i], edgecolor="#303030",
               linewidth=.45, hatch=["", "//"][i],
               yerr=[[v-l for v, l, h in data], [h-v for v, l, h in data]],
               error_kw=dict(lw=.8, capsize=2, capthick=.8))
        for pos, (v, _, hi) in zip(x, data):
            ax.annotate(f"{v:.{args.digits}f}", (pos, hi), xytext=(0, 3),
                        textcoords="offset points", ha="center", fontsize=8)
    ax.set_xticks(range(len(groups)), groups)
    ax.set_ylabel(args.ylabel)
    ax.set_ylim(0, (max(h for v, l, h in values.values()) or 1) * 1.18)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(.5, 1))
    for ext in ("pdf", "svg", "png"):
        fig.savefig(f"{args.output}.{ext}", dpi=600, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("output", help="Output stem without extension")
    parser.add_argument("--ylabel", default="Estimate")
    parser.add_argument("--digits", type=int, default=2)
    render(parser.parse_args())
