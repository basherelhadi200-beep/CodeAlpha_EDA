"""
CodeAlpha Data Analytics Internship - Task 2: Exploratory Data Analysis (EDA)
Dataset: books_dataset.csv (1,000 books scraped from books.toscrape.com)

Install first:  pip install pandas matplotlib seaborn
Run:            python eda_analysis.py   (books_dataset.csv must be in the same folder)

Outputs: charts in the folder  eda_charts/   and a text summary  eda_summary.txt
"""

import os
import io
import pandas as pd
import matplotlib
matplotlib.use("Agg")                      # save charts to files, don't open windows
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")
os.makedirs("eda_charts", exist_ok=True)

report = io.StringIO()


def say(text=""):
    """Print to screen and also keep for the summary file."""
    print(text)
    report.write(str(text) + "\n")


def save_chart(name):
    plt.tight_layout()
    plt.savefig(f"eda_charts/{name}.png", dpi=150)
    plt.close()


# ---------------------------------------------------------------- 1. Load data
df = pd.read_csv("books_dataset.csv")

say("=" * 60)
say("1. DATASET STRUCTURE")
say("=" * 60)
say(f"Rows: {df.shape[0]}   Columns: {df.shape[1]}")
say("\nColumns and data types:")
say(df.dtypes)
say("\nMissing values per column:")
say(df.isna().sum())
say(f"\nDuplicate rows: {df.duplicated().sum()}")
say(f"Duplicate titles: {df['title'].duplicated().sum()}")

say("\nSummary statistics (numbers):")
say(df[["price_gbp", "rating"]].describe().round(2))

# ------------------------------------------------ 2. Questions we want to answer
say("\n" + "=" * 60)
say("2. QUESTIONS AND FINDINGS")
say("=" * 60)

# Q1: How are prices distributed?
say("\nQ1. How are book prices distributed?")
say(f"   Min {df.price_gbp.min():.2f} | Median {df.price_gbp.median():.2f} | "
    f"Mean {df.price_gbp.mean():.2f} | Max {df.price_gbp.max():.2f} (GBP)")
plt.figure(figsize=(8, 5))
sns.histplot(df["price_gbp"], bins=30, kde=True, color="steelblue")
plt.title("Distribution of Book Prices")
plt.xlabel("Price (GBP)")
save_chart("01_price_distribution")

# Q2: How are ratings distributed?
say("\nQ2. How are star ratings distributed?")
rating_counts = df["rating"].value_counts().sort_index()
say(rating_counts)
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="rating", color="seagreen")
plt.title("Number of Books per Star Rating")
plt.xlabel("Rating (stars)")
save_chart("02_rating_distribution")

# Q3: Which categories have the most books?
say("\nQ3. Which categories have the most books?")
if "category" in df.columns and df["category"].notna().any():
    cat_counts = df["category"].value_counts()
    say(f"   Number of categories: {cat_counts.shape[0]}")
    say(cat_counts.head(10))
    plt.figure(figsize=(9, 6))
    sns.barplot(x=cat_counts.head(10).values, y=cat_counts.head(10).index, color="darkorange")
    plt.title("Top 10 Categories by Number of Books")
    plt.xlabel("Number of books")
    plt.ylabel("")
    save_chart("03_top_categories")

    # Q4: Which categories are the most expensive?
    say("\nQ4. Which categories have the highest average price? (categories with 10+ books)")
    cat_price = (df.groupby("category")["price_gbp"]
                   .agg(["mean", "count"])
                   .query("count >= 10")
                   .sort_values("mean", ascending=False)
                   .round(2))
    say(cat_price.head(10))
    top_price = cat_price.head(10)
    plt.figure(figsize=(9, 6))
    sns.barplot(x=top_price["mean"].values, y=top_price.index, color="mediumpurple")
    plt.title("Top 10 Categories by Average Price (10+ books)")
    plt.xlabel("Average price (GBP)")
    plt.ylabel("")
    save_chart("04_category_avg_price")
else:
    say("   (no category column found - run the scraper with FETCH_CATEGORY = True)")

# Q5: Does price depend on rating? (hypothesis test)
say("\nQ5. Hypothesis: higher-rated books are more expensive.")
say("   H0: there is no relationship between price and rating.")
avg_by_rating = df.groupby("rating")["price_gbp"].mean().round(2)
say("   Average price per rating:")
say(avg_by_rating)
pearson = df["price_gbp"].corr(df["rating"])
spearman = df["price_gbp"].corr(df["rating"], method="spearman")
say(f"   Pearson correlation:  {pearson:.3f}")
say(f"   Spearman correlation: {spearman:.3f}")
if abs(spearman) < 0.1:
    say("   -> Correlation is very weak: price and rating are practically unrelated (H0 is kept).")
elif abs(spearman) < 0.3:
    say("   -> Weak relationship.")
else:
    say("   -> Noticeable relationship.")
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="rating", y="price_gbp", color="lightcoral")
plt.title("Price by Star Rating")
plt.xlabel("Rating (stars)")
plt.ylabel("Price (GBP)")
save_chart("05_price_by_rating")

# Q6: Availability
say("\nQ6. How many books are in stock?")
stock = df["in_stock"].value_counts()
say(stock)

# ---------------------------------------------------------------- 3. Outliers
say("\n" + "=" * 60)
say("3. OUTLIERS AND DATA ISSUES")
say("=" * 60)
q1, q3 = df["price_gbp"].quantile([0.25, 0.75])
iqr = q3 - q1
low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
outliers = df[(df["price_gbp"] < low) | (df["price_gbp"] > high)]
say(f"Price outliers (IQR method, outside {low:.2f} - {high:.2f}): {len(outliers)}")
if len(outliers):
    say(outliers[["title", "price_gbp"]].head(10))
plt.figure(figsize=(8, 3))
sns.boxplot(x=df["price_gbp"], color="skyblue")
plt.title("Price Outliers (Box Plot)")
plt.xlabel("Price (GBP)")
save_chart("06_price_outliers")

say("\nData issues check:")
say(f"   Missing values: {int(df.isna().sum().sum())}")
say(f"   Prices <= 0: {int((df.price_gbp <= 0).sum())}")
say(f"   Ratings outside 1-5: {int((~df.rating.between(1, 5)).sum())}")

# ----------------------------------------------------------------- 4. Save text
with open("eda_summary.txt", "w", encoding="utf-8") as f:
    f.write(report.getvalue())

print("\nDone. Charts saved in eda_charts/ and the summary in eda_summary.txt")
