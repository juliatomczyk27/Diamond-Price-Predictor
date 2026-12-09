import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/diamonds.csv")

# Data cleaning
invalid = (df[["x", "y", "z"]] <= 0).any(axis=1)
df = df.loc[~invalid].copy()
df = df.dropna()

df = df.rename(columns={
    "x": "length",
    "y": "width",
    "z": "height"
})

# Quality grades in order from worst to best
category_orders = {
    "cut": ["Fair", "Good", "Very Good", "Premium", "Ideal"],
    "color": ["J", "I", "H", "G", "F", "E", "D"],
    "clarity": ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"],
}
for column, order in category_orders.items():
    category_orders[column] = [c for c in order if c in df[column].unique()]

# Sample for scatter plots so they stay readable
sample = df.sample(n=min(5000, len(df)), random_state=42)

# 1. Price distribution
plt.figure(figsize=(8, 5))
plt.hist(df["price"], bins=50)
plt.xlabel("Price ($)")
plt.ylabel("Number of diamonds")
plt.title("Diamond Price Distribution")
plt.grid(axis="y", alpha=0.3)
plt.show()

# 2. Numerical feature distributions
# (length, width and height are left out: they track carat almost exactly,
# see the heatmap)
numeric_columns = ["carat", "depth", "table"]

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
for ax, column in zip(axes, numeric_columns):
    ax.hist(df[column], bins=40, edgecolor="black")
    ax.set_title(f"{column} distribution")
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    ax.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.show()

# 3. Number of diamonds by cut, color and clarity
fig, axes = plt.subplots(1, 3, figsize=(16, 5))
for ax, (column, order) in zip(axes, category_orders.items()):
    counts = df[column].value_counts().reindex(order)
    ax.bar(counts.index, counts.values)
    ax.set_title(f"Number of diamonds by {column}")
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    ax.tick_params(axis="x", rotation=45)
plt.tight_layout()
plt.show()

# 4. Correlation heatmap
correlation = df[
    ["carat", "depth", "table", "price", "length", "width", "height"]
].corr()

plt.figure(figsize=(9, 7))
image = plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)
plt.xticks(range(len(correlation.columns)), correlation.columns)
plt.yticks(range(len(correlation.columns)), correlation.columns)
for i in range(len(correlation.columns)):
    for j in range(len(correlation.columns)):
        plt.text(j, i, round(correlation.iloc[i, j], 2),
                 ha="center", va="center")
plt.colorbar(image, label="Correlation")
plt.title("Correlation Heatmap")
plt.tight_layout()
plt.show()


# 5-7. Price by cut / color / clarity
# Left: boxplot of price per grade. Right: carat vs price colored by grade.
# Better grades often show LOWER median prices in the boxplot because those
# stones tend to be smaller; the scatter shows that at the same carat,
# better grades are more expensive.
def price_by_category(column, order):
    fig, (ax_box, ax_scatter) = plt.subplots(1, 2, figsize=(15, 5))

    data = [df.loc[df[column] == grade, "price"] for grade in order]
    ax_box.boxplot(data, showfliers=False)
    ax_box.set_xticks(range(1, len(order) + 1), order)
    ax_box.set_title(f"Price by {column}")
    ax_box.set_xlabel(column)
    ax_box.set_ylabel("Price ($)")
    ax_box.grid(axis="y", alpha=0.3)

    for grade in order:
        subset = sample[sample[column] == grade]
        ax_scatter.scatter(subset["carat"], subset["price"],
                           alpha=0.3, s=10, label=grade)
    ax_scatter.set_title(f"Carat vs price by {column}")
    ax_scatter.set_xlabel("Carat")
    ax_scatter.set_ylabel("Price ($)")
    ax_scatter.legend(title=column.capitalize())
    ax_scatter.grid(alpha=0.3)

    plt.tight_layout()
    plt.show()

for column, order in category_orders.items():
    price_by_category(column, order)