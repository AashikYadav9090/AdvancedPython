"""Lab 4 - Matplotlib & Seaborn: telling stories with data."""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

rng = np.random.default_rng(0)
df = pd.DataFrame({
    "hours":  rng.uniform(1, 12, 120),
    "group":  rng.choice(["A", "B", "C"], 120),
})
df["score"] = 40 + 4.5 * df["hours"] + rng.normal(0, 6, 120)

# 1. Matplotlib: 2x2 dashboard
fig, ax = plt.subplots(2, 2, figsize=(11, 8))
x = np.linspace(0, 2 * np.pi, 100)
ax[0, 0].plot(x, np.sin(x), label="sin"); ax[0, 0].plot(x, np.cos(x), label="cos")
ax[0, 0].set(title="Line plot", xlabel="x"); ax[0, 0].legend()
ax[0, 1].scatter(df["hours"], df["score"], alpha=0.6); ax[0, 1].set_title("Scatter")
ax[1, 0].hist(df["score"], bins=15, color="teal"); ax[1, 0].set_title("Histogram")
df.groupby("group")["score"].mean().plot.bar(ax=ax[1, 1], title="Mean score by group")
plt.tight_layout()
plt.savefig("matplotlib_dashboard.png", dpi=150)

# 2. Seaborn: statistical plots in one line each
sns.set_theme(style="whitegrid")
sns.lmplot(data=df, x="hours", y="score", hue="group")
plt.savefig("seaborn_regression.png", dpi=150)

plt.figure()
sns.boxplot(data=df, x="group", y="score")
plt.savefig("seaborn_boxplot.png", dpi=150)

plt.figure()
sns.heatmap(df[["hours", "score"]].corr(), annot=True, cmap="coolwarm")
plt.savefig("seaborn_heatmap.png", dpi=150)
print("Saved 4 figures!")
