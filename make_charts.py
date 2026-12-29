"""Redraw two charts from the CSV files."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
OUT = ROOT


def bar(df, label, value, title, xlabel, filename, colors, fmt, log=False):
    fig, ax = plt.subplots(figsize=(9, 4.5))
    bars = ax.barh(df[label], df[value], color=colors, log=log)
    ax.bar_label(bars, fmt=fmt, padding=3)
    ax.invert_yaxis()
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.margins(x=0.15)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=160)
    plt.close(fig)


cap = pd.read_csv(ROOT / "installed_capacity_june_2026.csv")
cap["gw"] = cap["capacity_mw"] / 1000
bar(cap, "source", "gw", "India installed capacity, 30 June 2026 (CEA)", "GW",
    "chart_capacity.png",
    ["#555555" if g == "fossil" else "#e69f00" for g in cap["group"]], "%.1f")

sto = pd.read_csv(ROOT / "storage_gwh.csv")
bar(sto, "stage", "gwh", "Energy storage: delivered vs required", "GWh (log scale)",
    "chart_storage.png", "#0072b2", "%g", log=True)
