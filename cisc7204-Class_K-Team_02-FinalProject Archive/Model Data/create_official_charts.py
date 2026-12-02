from pathlib import Path
import glob

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


DATA_DIR = Path("/Users/pico/.codex/tmp/proposal_mc65824/official_epd")
OUT_DIR = Path("/Users/pico/.codex/tmp/proposal_mc65824/proposal_figures")
OUT_DIR.mkdir(parents=True, exist_ok=True)

BEACHES = [
    "Butterfly Beach",
    "Golden Beach",
    "Repulse Bay Beach",
    "Shek O Beach",
    "Clear Water Bay First Beach",
    "Silver Mine Bay Beach",
]

SHORT_NAMES = {
    "Butterfly Beach": "Butterfly",
    "Golden Beach": "Golden",
    "Repulse Bay Beach": "Repulse Bay",
    "Shek O Beach": "Shek O",
    "Clear Water Bay First Beach": "Clear Water Bay 1",
    "Silver Mine Bay Beach": "Silver Mine Bay",
}


def geometric_mean(values):
    values = pd.to_numeric(values, errors="coerce").dropna()
    values = values[values > 0]
    return float(np.exp(np.log(values).mean())) if len(values) else np.nan


frames = []
for file_path in sorted(glob.glob(str(DATA_DIR / "epd_*.csv"))):
    year = int(Path(file_path).stem.split("_")[-1])
    frame = pd.read_csv(file_path, encoding="utf-8-sig")
    frame = frame.rename(
        columns={
            "Beach Name": "Beach",
            "Sampling Date (DD/MM/YYYY)": "Date",
            "E. coli count per 100mL on the sampling date": "E_coli",
        }
    )
    frame["Date"] = pd.to_datetime(frame["Date"], dayfirst=True, errors="coerce")
    frame["E_coli"] = pd.to_numeric(frame["E_coli"], errors="coerce")
    frame["Year"] = year
    frames.append(frame)

df = pd.concat(frames, ignore_index=True)
df = df[df["Beach"].isin(BEACHES)].dropna(subset=["Date", "E_coli"])
df = df[df["E_coli"] > 0].copy()
df["Beach short"] = df["Beach"].map(SHORT_NAMES)
month = df["Date"].dt.month
df["Season"] = np.select(
    [month.isin([3, 4, 5]), month.isin([6, 7, 8]), month.isin([9, 10, 11])],
    ["Spring", "Summer", "Autumn"],
    default="Winter",
)

sns.set_theme(style="whitegrid", context="paper")
palette = sns.color_palette("colorblind", n_colors=len(BEACHES))

annual = (
    df.groupby(["Year", "Beach short"], sort=False)["E_coli"]
    .apply(geometric_mean)
    .rename("Geometric mean")
    .reset_index()
)

fig, ax = plt.subplots(figsize=(10.8, 5.4))
for colour, beach in zip(palette, [SHORT_NAMES[b] for b in BEACHES]):
    part = annual[annual["Beach short"] == beach].sort_values("Year")
    ax.plot(part["Year"], part["Geometric mean"], marker="o", linewidth=2.2, markersize=5.5, label=beach, color=colour)
ax.axhline(24, color="#2E7D32", linestyle="--", linewidth=1.3, label="Good/Fair boundary 24")
ax.axhline(180, color="#C62828", linestyle="--", linewidth=1.3, label="Fair/Poor boundary 180")
ax.set_yscale("log")
ax.set_xticks([2021, 2022, 2023, 2024, 2025])
ax.set_xlabel("Year")
ax.set_ylabel("Geometric mean E. coli count per 100 mL  log scale")
ax.set_title("Official EPD samples show different annual patterns across the six beaches", fontsize=13, weight="bold", pad=10)
ax.legend(ncol=2, frameon=False, fontsize=8.5, loc="upper left")
ax.grid(True, which="major", color="#D9D9D9", linewidth=0.7)
ax.grid(False, which="minor")
fig.tight_layout()
fig.savefig(OUT_DIR / "figure1_official_annual_geomean.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

season_order = ["Spring", "Summer", "Autumn", "Winter"]
heat = (
    df.groupby(["Beach short", "Season"], sort=False)["E_coli"]
    .apply(geometric_mean)
    .unstack()
    .reindex(index=[SHORT_NAMES[b] for b in BEACHES], columns=season_order)
)

fig, ax = plt.subplots(figsize=(9.6, 4.8))
sns.heatmap(
    heat,
    annot=True,
    fmt=".0f",
    cmap="YlOrRd",
    linewidths=0.7,
    linecolor="white",
    cbar_kws={"label": "Geometric mean E. coli count per 100 mL"},
    ax=ax,
)
ax.set_xlabel("Season")
ax.set_ylabel("")
ax.set_title("Seasonal E. coli patterns vary by beach in the official EPD records", fontsize=13, weight="bold", pad=10)
ax.tick_params(axis="y", rotation=0)
fig.tight_layout()
fig.savefig(OUT_DIR / "figure2_official_season_heatmap.png", dpi=300, bbox_inches="tight", facecolor="white")
plt.close(fig)

summary = {
    "rows": int(len(df)),
    "start": str(df["Date"].min().date()),
    "end": str(df["Date"].max().date()),
    "beaches": int(df["Beach"].nunique()),
}
print(summary)
print(annual.pivot(index="Beach short", columns="Year", values="Geometric mean").round(1).to_string())
print(heat.round(1).to_string())
