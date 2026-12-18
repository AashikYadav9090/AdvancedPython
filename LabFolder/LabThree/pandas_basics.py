"""Lab 3 - Pandas: tables, cleaning, grouping, merging."""
import numpy as np
import pandas as pd

# 1. Build a DataFrame
df = pd.DataFrame({
    "student": ["Asha", "Ben", "Chen", "Dia", "Eli", "Fay"],
    "course":  ["DS", "DS", "ML", "ML", "DS", "ML"],
    "score":   [88, 92, np.nan, 75, 64, 81],
    "hours":   [10, 12, 8, 6, 4, 9],
})
print(df.head(), df.info(), df.describe(), sep="\n\n")

# 2. Selecting & filtering
print(df[["student", "score"]])
print(df[df["score"] > 80])
print(df.loc[0, "score"], df.iloc[1, 2])

# 3. Missing values
print("missing:\n", df.isna().sum())
df["score"] = df["score"].fillna(df["score"].mean())

# 4. New columns
df["efficiency"] = df["score"] / df["hours"]
df["passed"] = np.where(df["score"] >= 70, "yes", "no")

# 5. GroupBy & aggregation
print(df.groupby("course")["score"].agg(["mean", "max", "count"]))

# 6. Sorting
print(df.sort_values("score", ascending=False).head(3))

# 7. Merge (SQL-style join)
info = pd.DataFrame({"course": ["DS", "ML"], "teacher": ["Dr. Rao", "Dr. Lee"]})
print(df.merge(info, on="course", how="left"))

# 8. Pivot table
print(df.pivot_table(index="course", columns="passed", values="score", aggfunc="mean"))

# 9. File I/O
df.to_csv("students.csv", index=False)
print(pd.read_csv("students.csv").shape)
