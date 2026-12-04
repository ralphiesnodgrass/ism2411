import pandas as pd

# Exercise 1: load it
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2: filter by region
south = df[df["region"] == "South"]
print(len(south))
print(south.head())

# Exercise 3: top 5 by revenue
print(df.sort_values("revenue", ascending=False).head(5))

# Exercise 4: two-condition filter
big_south = df[(df["region"] == "South") & (df["revenue"] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5: new column
df["per_unit"] = df["revenue"] / df["quantity"]
print(df.head())
print(df["per_unit"].mean())

# Exercise 6: unique values
print(df["region"].unique())
print(df["region"].value_counts())

# Exercise 7: select columns
subset = df[["region", "product", "revenue"]]
print(subset.shape)

# Exercise 8: save
df.to_csv("data/explored.csv", index=False)