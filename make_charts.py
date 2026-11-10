"""Generate the README charts from the price data in each project's data/ folder.

The analysis itself was done in Excel (see calculations.xlsx in each folder).
This script only re-computes the same numbers to draw the charts.
Usage: python make_charts.py   (requires pandas, numpy, matplotlib)
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).parent
BLUE, ORANGE = "#2a78d6", "#eb6834"
INK, MUTED, GRID = "#0b0b0b", "#52514e", "#e4e3df"

plt.rcParams.update({
    "figure.facecolor": "white", "axes.facecolor": "white",
    "axes.edgecolor": GRID, "axes.labelcolor": MUTED, "axes.grid": True,
    "grid.color": GRID, "grid.linewidth": 0.8, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.spines.top": False, "axes.spines.right": False,
    "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold",
    "axes.titlecolor": INK, "legend.frameon": False,
})


def market_model(returns, stock, est_end):
    """OLS of stock returns on WIG20 returns over the estimation window."""
    est = returns.loc[:est_end]
    beta, alpha = np.polyfit(est["wig20"], est[stock], 1)
    resid = est[stock] - alpha - beta * est["wig20"]
    sigma = np.sqrt((resid ** 2).sum() / (len(est) - 2))
    return alpha, beta, sigma


def event_study():
    folder = ROOT / "01-event-study-safe-loan-2pct"
    prices = pd.read_csv(folder / "data" / "prices.csv", parse_dates=["date"], index_col="date")
    returns = prices.pct_change().dropna()
    stocks = {"dom_development": ("Dom Development", BLUE), "atal": ("Atal", ORANGE)}
    est_end, ev_start, ev_end = "2023-02-27", "2023-02-28", "2023-03-28"  # wide window (±10 sessions)
    event_day = pd.Timestamp("2023-03-14")

    results = {}
    for col in stocks:
        a, b, s = market_model(returns, col, est_end)
        ev = returns.loc[ev_start:ev_end]
        ar = ev[col] - a - b * ev["wig20"]
        results[col] = (ar, s)

    # Chart 1: cumulative abnormal returns
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for col, (label, color) in stocks.items():
        car = results[col][0].cumsum() * 100
        ax.plot(car.index, car.values, color=color, linewidth=2, marker="o", markersize=4, label=label)
        ax.annotate(f"{label}: {car.iloc[-1]:.1f}%", (car.index[-1], car.iloc[-1]),
                    xytext=(6, 0), textcoords="offset points", va="center", color=INK, fontsize=9)
    ax.axvline(event_day, color=MUTED, linestyle="--", linewidth=1)
    ax.text(event_day, ax.get_ylim()[1], " 14.03.2023 – bill adopted", color=MUTED, va="top", fontsize=9)
    ax.axhline(0, color=MUTED, linewidth=0.8)
    ax.set_title("Cumulative abnormal return (CAR), event window ±10 sessions")
    ax.set_ylabel("CAR (%)")
    ax.legend(loc="upper left")
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(folder / "img" / "car.png", dpi=150)
    plt.close(fig)

    # Chart 2: daily abnormal returns with 95% significance band
    fig, axes = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    for ax, (col, (label, color)) in zip(axes, stocks.items()):
        ar, s = results[col]
        signif = (ar / s).abs() >= 1.96
        ax.bar(ar.index, ar * 100, color=[color if x else color + "66" for x in signif], width=0.8)
        ax.axhspan(-1.96 * s * 100, 1.96 * s * 100, color=GRID, alpha=0.6, zorder=0)
        ax.axvline(event_day, color=MUTED, linestyle="--", linewidth=1)
        ax.set_title(label)
        ax.tick_params(axis="x", rotation=45)
    axes[0].set_ylabel("Abnormal return (%)")
    fig.suptitle("Daily abnormal returns – solid bars are significant at 5% (outside grey band)",
                 color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(folder / "img" / "abnormal_returns.png", dpi=150)
    plt.close(fig)


def apt():
    folder = ROOT / "02-apt-arbitrage"
    prices = pd.read_csv(folder / "data" / "prices.csv", parse_dates=["date"], index_col="date")
    returns = prices.pct_change().dropna()
    names = {"creotech": "Creotech", "scanway": "Scanway", "xtpl": "XTPL"}
    pts = {}
    for col in names:
        beta, _ = np.polyfit(returns["wig20"], returns[col], 1)
        pts[col] = (beta, returns[col].mean())

    (b1, r1), (b2, r2) = pts["xtpl"], pts["scanway"]
    lam = (r2 - r1) / (b2 - b1)
    rf = r1 - b1 * lam
    bc, rc = pts["creotech"]
    r_model = rf + lam * bc

    fig, ax = plt.subplots(figsize=(7, 4.5))
    xs = np.linspace(0.2, 1.4, 50)
    ax.plot(xs, (rf + lam * xs) * 100, color=BLUE, linewidth=2,
            label=f"APT line: E(r) = {rf*100:.2f}% + {lam*100:.2f}% · β")
    for col, (b, r) in pts.items():
        color = ORANGE if col == "creotech" else BLUE
        ax.scatter(b * 1, r * 100, s=60, color=color, zorder=3, edgecolor="white", linewidth=2)
        ax.annotate(f"{names[col]}\nβ={b:.2f}, r̄={r*100:.2f}%", (b, r * 100), xytext=(8, -4),
                    textcoords="offset points", fontsize=9, color=INK)
    ax.annotate("", xy=(bc, r_model * 100), xytext=(bc, rc * 100),
                arrowprops=dict(arrowstyle="<->", color=MUTED))
    ax.text(bc - 0.03, (rc + r_model) / 2 * 100, f"mispricing\n{(rc - r_model)*100:.2f} pp / week",
            ha="right", va="center", fontsize=9, color=MUTED)
    ax.axhline(0, color=MUTED, linewidth=0.8)
    ax.set_xlabel("Beta (β) vs WIG20")
    ax.set_ylabel("Mean weekly return (%)")
    ax.set_title("APT line and the undervalued stock (Creotech)")
    ax.legend(loc="lower right")
    fig.tight_layout()
    fig.savefig(folder / "img" / "apt_line.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    event_study()
    apt()
    print("Charts saved to */img/")
