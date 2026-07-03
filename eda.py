import pandas as pd
import matplotlib.pyplot as plt
import os

# Create charts folder if it doesn't exist
if not os.path.exists("charts"):
    os.makedirs("charts")

# Load dataset
df = pd.read_csv("dataset.csv")

# -----------------------------
# Basic Information
# -----------------------------
print("=" * 50)
print("DATASET INFORMATION")
print("=" * 50)

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

# -----------------------------
# Data Cleaning
# -----------------------------
df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .str.replace("Â", "", regex=False)
    .astype(float)
)

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

df["Rating"] = df["Rating"].map(rating_map)

# -----------------------------
# Summary Statistics
# -----------------------------
print("\nSummary Statistics")
print(df.describe())

# -----------------------------
# Chart 1 - Rating Distribution
# -----------------------------
plt.figure(figsize=(6,4))
df["Rating"].value_counts().sort_index().plot(kind="bar")
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("charts/rating_distribution.png")
plt.close()

# -----------------------------
# Chart 2 - Price Distribution
# -----------------------------
plt.figure(figsize=(6,4))
plt.hist(df["Price"], bins=10)
plt.title("Price Distribution")
plt.xlabel("Price (£)")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/price_distribution.png")
plt.close()

# -----------------------------
# Chart 3 - Availability
# -----------------------------
plt.figure(figsize=(6,4))
df["Availability"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.ylabel("")
plt.title("Book Availability")
plt.tight_layout()
plt.savefig("charts/availability_chart.png")
plt.close()

# -----------------------------
# Chart 4 - Top 10 Expensive Books
# -----------------------------
top10 = df.nlargest(10, "Price")

plt.figure(figsize=(10,5))
plt.bar(top10["Title"], top10["Price"])
plt.xticks(rotation=90)
plt.title("Top 10 Most Expensive Books")
plt.xlabel("Book Title")
plt.ylabel("Price (£)")
plt.tight_layout()
plt.savefig("charts/top10_expensive_books.png")
plt.close()

print("\nEDA Completed Successfully!")
print("Charts saved inside the 'charts' folder.")