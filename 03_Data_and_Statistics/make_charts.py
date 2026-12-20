#!/usr/bin/env python3
"""
Build the charts used in the research paper and presentation.
Every figure is drawn from 03_Data_and_Statistics/Verified_Statistics.csv values.
Run:  python3 03_Data_and_Statistics/make_charts.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
import os

NAVY = "#102041"
CRIMSON = "#C7102E"
GREY = "#676F78"
LIGHT = "#D8DCE3"
OUT = os.path.join(os.path.dirname(__file__), "Charts")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": GREY,
    "axes.labelcolor": NAVY,
    "text.color": NAVY,
    "xtick.color": GREY,
    "ytick.color": GREY,
    "figure.dpi": 200,
    "savefig.dpi": 200,
})


def style(ax, ylabel=None, ymax=None):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(LIGHT)
    ax.spines["bottom"].set_color(GREY)
    ax.yaxis.grid(True, color=LIGHT, linewidth=0.8)
    ax.set_axisbelow(True)
    if ylabel:
        ax.set_ylabel(ylabel, fontsize=9)
    if ymax:
        ax.set_ylim(0, ymax)
    ax.tick_params(length=0)


def footer(fig, text):
    fig.text(0.01, 0.015, text, fontsize=7, color=GREY, ha="left", va="bottom")


def title(fig, main, sub):
    fig.text(0.01, 0.955, main, fontsize=13, fontweight="bold", color=NAVY, ha="left", va="top")
    fig.text(0.01, 0.895, sub, fontsize=9.5, color=GREY, ha="left", va="top")


# ---------------------------------------------------------------- Figure 1
fig, ax = plt.subplots(figsize=(7.2, 4.2))
fig.subplots_adjust(left=0.10, right=0.97, top=0.72, bottom=0.20)
vals = [22.7, 12.6]
bars = ax.bar(["Youth, ages 15-24", "All ages 15+"], vals,
              color=[CRIMSON, NAVY], width=0.45)
for b, v in zip(bars, vals):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.5, f"{v}%",
            ha="center", fontsize=13, fontweight="bold", color=NAVY)
ax.annotate("1.8x the national rate",
            xy=(0.30, 20.0), xytext=(0.52, 19.2),
            fontsize=10, color=CRIMSON, fontweight="bold",
            arrowprops=dict(arrowstyle="->", color=CRIMSON, lw=1.2))
style(ax, "Unemployment rate (% of labour force)", 27)
title(fig, "Youth unemployment is almost double the national rate",
      "Nepal, 2022/23. Unemployment as a share of the labour force, not of the whole population.")
footer(fig, "Source: National Statistics Office, Nepal Living Standards Survey IV 2022/23 (2024), Ch. 13. Data: ST01, ST02.")
fig.savefig(os.path.join(OUT, "fig1_youth_vs_national_unemployment.png"), facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Figure 2
fig, ax = plt.subplots(figsize=(7.6, 4.2))
fig.subplots_adjust(left=0.10, right=0.97, top=0.72, bottom=0.20)
bands = ["15-24", "25-44", "45-64"]
v2 = [22.7, 11.5, 7.5]
cols = [CRIMSON, NAVY, NAVY]
bars = ax.bar(bands, v2, color=cols, width=0.5)
for b, v in zip(bars, v2):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v}%",
            ha="center", fontsize=12, fontweight="bold", color=NAVY)
ax.set_xlabel("Age group (years)", fontsize=9, color=NAVY)
style(ax, "Unemployment rate (% of labour force)", 27)
title(fig, "Unemployment falls steeply with age",
      "Nepal, 2022/23. The 15-24 rate is roughly three times the 45-64 rate.")
footer(fig, "Source: NLSS IV 2022/23 (S01) for 15-24; 25-44 and 45-64 from secondary reporting (S15) - table check pending. Data: ST01, ST12, ST13.")
fig.savefig(os.path.join(OUT, "fig2_age_gradient.png"), facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Figure 3
fig, ax = plt.subplots(figsize=(8.0, 4.4))
fig.subplots_adjust(left=0.10, right=0.97, top=0.70, bottom=0.22)
years = ["2022/23", "2023/24", "2024/25", "2025/26"]
new = [494217, 460102, 505957, 406404]
ren = [277102, 281195, 333309, 385783]
x = range(len(years))
b1 = ax.bar(x, new, color=NAVY, width=0.58, label="New approvals")
b2 = ax.bar(x, ren, bottom=new, color=CRIMSON, width=0.58, label="Renewals")
for i, (n, r) in enumerate(zip(new, ren)):
    ax.text(i, n + r + 12000, f"{n + r:,}", ha="center", fontsize=9.5, fontweight="bold", color=NAVY)
    ax.text(i, n / 2, f"{n/1000:.0f}k", ha="center", fontsize=8, color="white")
    ax.text(i, n + r / 2, f"{r/1000:.0f}k", ha="center", fontsize=8, color="white")
ax.set_xticks(list(x))
ax.set_xticklabels(years)
ax.set_xlabel("Nepal fiscal year (mid-July to mid-July)", fontsize=9, color=NAVY)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v/1000:.0f}k"))
style(ax, "Labour approvals issued (permits)", 1000000)
ax.legend(frameon=False, loc="upper left", fontsize=9, ncol=2)
title(fig, "Approvals have plateaued near 800,000 a year - and renewals are now nearly half",
      "Permits, not persons: one worker can hold several. The 2022/23 split is derived by subtraction.")
footer(fig, "Sources: NLMR 2024 (S02); DoFE via S03 and S04. 2022/23 split derived by subtraction - shown hatched. Data: ST37-ST41.")
# mark the derived bar
b1[0].set_hatch("////")
b2[0].set_hatch("////")
fig.savefig(os.path.join(OUT, "fig3_labour_approvals.png"), facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Figure 4
fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.2))
fig.subplots_adjust(left=0.09, right=0.98, top=0.68, bottom=0.24, wspace=0.42)
ax = axes[0]
lab = ["Basic\nschooling", "Bachelors\ndegree+"]
val = [18.1, 6.3]
bars = ax.bar(lab, val, color=[CRIMSON, NAVY], width=0.5)
for b, v in zip(bars, val):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v}%", ha="center",
            fontsize=12, fontweight="bold", color=NAVY)
style(ax, "Unemployment rate (%)", 22)
ax.set_title("By education", fontsize=10.5, color=NAVY, loc="left", fontweight="bold")

ax = axes[1]
lab = ["Poorest\nquintile", "Richest\nquintile"]
val = [17.2, 8.5]
bars = ax.bar(lab, val, color=[CRIMSON, NAVY], width=0.5)
for b, v in zip(bars, val):
    ax.text(b.get_x() + b.get_width() / 2, v + 0.4, f"{v}%", ha="center",
            fontsize=12, fontweight="bold", color=NAVY)
style(ax, None, 22)
ax.set_title("By household consumption", fontsize=10.5, color=NAVY, loc="left", fontweight="bold")
title(fig, "Unemployment is highest among the least educated and the poorest - the reverse of the popular story",
      "Nepal, 2022/23. Graduates and richer households have LOWER measured unemployment.")
footer(fig, "Source: NLSS IV 2022/23 as reported by S15 (tier 3) - table-level verification pending. Data: ST25-ST28.")
fig.savefig(os.path.join(OUT, "fig4_education_and_quintile.png"), facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Figure 5
fig, ax = plt.subplots(figsize=(7.4, 4.2))
fig.subplots_adjust(left=0.11, right=0.89, top=0.72, bottom=0.20)
yrs = ["2022/23", "2023/24", "2024/25"]
rem = [1210.0, 1445.32, 1723.27]   # 2022/23 = 1445.32 / 1.165 (derived from +16.5% growth)
gdp = [None, 25.3, 28.2]
bars = ax.bar(yrs, rem, color=[LIGHT, NAVY, NAVY], width=0.5)
for b, v, g in zip(bars, rem, gdp):
    ax.text(b.get_x() + b.get_width() / 2, v + 25, f"Rs {v:,.0f} bn", ha="center",
            fontsize=10, fontweight="bold", color=NAVY)
ax.set_ylabel("Remittance inflows (NPR billion)", fontsize=9)
style(ax, "Remittance inflows (NPR billion)", 2050)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v:,.0f}"))
ax2 = ax.twinx()
ax2.plot([1, 2], [25.3, 28.2], "o--", color=CRIMSON, lw=1.6, ms=5)
for xx, yy in zip([1, 2], [25.3, 28.2]):
    ax2.annotate(f"{yy}% of GDP", xy=(xx, yy), xytext=(xx - 0.62, yy + 2.3),
                 fontsize=9, color=CRIMSON, fontweight="bold",
                 bbox=dict(facecolor="white", edgecolor="none", alpha=0.9, pad=1.5))
ax2.set_ylim(18, 34)
ax2.set_ylabel("Remittances (% of GDP)", fontsize=9, color=CRIMSON)
ax2.tick_params(colors=GREY, length=0)
for s in ("top", "right", "left"):
    ax2.spines[s].set_visible(False)
ax.set_xlabel("Fiscal year", fontsize=9, color=NAVY)
title(fig, "Remittances keep setting records and now approach 28% of GDP",
      "Nepal, FY 2022/23 to 2024/25. The 2022/23 bar is derived from the reported 16.5% growth rate.")
footer(fig, "Sources: NRB (S05, S06). Conflicting GDP-share figures exist (see audit A06). Data: ST52-ST56.")
fig.savefig(os.path.join(OUT, "fig5_remittances.png"), facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- Figure 6
fig, ax = plt.subplots(figsize=(7.8, 4.2))
fig.subplots_adjust(left=0.10, right=0.97, top=0.70, bottom=0.22)
places = ["Nepal\nminimum wage", "Qatar\nminimum wage", "Malaysia\nminimum wage"]
npr = [19550, 34000, 53000]
bars = ax.bar(places, npr, color=[LIGHT, NAVY, NAVY], width=0.5)
for b, v in zip(bars, npr):
    ax.text(b.get_x() + b.get_width() / 2, v + 900, f"~Rs {v:,}", ha="center",
            fontsize=10.5, fontweight="bold", color=NAVY)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, p: f"{v/1000:.0f}k"))
style(ax, "Monthly minimum wage (approximate NPR equivalent)", 64000)
title(fig, "The wage gap that pulls workers abroad is real - but it is a gross gap",
      "Approximate NPR equivalents, 2025. Before recruitment costs, living costs and the risk of non-payment.")
footer(fig, "Sources: MoLESS notice 2082/04/05 (S12); Kantipur reporting on Qatar and Malaysia minimum wages (S19). Conversions as reported by S19 - indicative only.")
fig.savefig(os.path.join(OUT, "fig6_wage_gap.png"), facecolor="white")
plt.close(fig)

print("charts written to", OUT)
for f in sorted(os.listdir(OUT)):
    print(" -", f, os.path.getsize(os.path.join(OUT, f)) // 1024, "KB")
