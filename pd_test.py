import pandas as pd
df = pd.read_csv("students.csv")
print(df.shape)
print(df["city"].nunique())
print(df.describe().loc[["mean", "max"]].round(1))