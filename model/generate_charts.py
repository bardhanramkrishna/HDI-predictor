import pandas as pd
import matplotlib
matplotlib.use("Agg")  # No GUI backend needed, just save to file
import matplotlib.pyplot as plt
import os

DATA_PATH = "data/hdi_cleaned.csv"
CHARTS_DIR = "static/charts"

def generate_charts():
    df = pd.read_csv(DATA_PATH)
    os.makedirs(CHARTS_DIR, exist_ok=True)

    # 1. HDI Distribution (histogram)
    plt.figure(figsize=(6, 4))
    plt.hist(df["HDI"], bins=15, color="#2563eb", edgecolor="white")
    plt.title("HDI Distribution")
    plt.xlabel("HDI Score")
    plt.ylabel("Number of Countries")
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/hdi_distribution.png")
    plt.close()

    # 2. Top 10 Countries by HDI (bar chart)
    top10 = df.sort_values("HDI", ascending=False).drop_duplicates("Country").head(10)
    plt.figure(figsize=(6, 4))
    plt.barh(top10["Country"], top10["HDI"], color="#16a34a")
    plt.title("Top 10 Countries by HDI")
    plt.xlabel("HDI Score")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/top10_countries.png")
    plt.close()

    # 3. HDI Category Count (bar chart)
    category_order = ["Low", "Medium", "High", "Very High"]
    counts = df["HDI Category"].value_counts().reindex(category_order).fillna(0)
    plt.figure(figsize=(6, 4))
    plt.bar(counts.index, counts.values, color=["#dc2626", "#f59e0b", "#2563eb", "#16a34a"])
    plt.title("HDI Category Count")
    plt.xlabel("Category")
    plt.ylabel("Number of Countries")
    plt.tight_layout()
    plt.savefig(f"{CHARTS_DIR}/category_count.png")
    plt.close()

    # 4. Average HDI by Year (line chart) - only if 'Year' column exists
    if "Year" in df.columns:
        avg_by_year = df.groupby("Year")["HDI"].mean().sort_index()
        plt.figure(figsize=(6, 4))
        plt.plot(avg_by_year.index, avg_by_year.values, marker="o", color="#7c3aed")
        plt.title("Average HDI by Year")
        plt.xlabel("Year")
        plt.ylabel("Average HDI")
        plt.tight_layout()
        plt.savefig(f"{CHARTS_DIR}/avg_hdi_by_year.png")
        plt.close()
    else:
        print("No 'Year' column found — skipping Average HDI by Year chart.")

    print(f"Charts generated and saved to {CHARTS_DIR}/")

if __name__ == "__main__":
    generate_charts()