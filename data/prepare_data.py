import pandas as pd
import re
import os

RAW_PATH = "data/HDR25_raw.csv"
OUT_PATH = "data/hdi_cleaned.csv"

def label_hdi_category(hdi_value):
    if hdi_value >= 0.80:
        return "Very High"
    elif hdi_value >= 0.70:
        return "High"
    elif hdi_value >= 0.55:
        return "Medium"
    else:
        return "Low"

def extract_indicator(df, prefix, out_name):
    """Pulls all year columns for one indicator (e.g. 'le_1990'...'le_2023') into long format."""
    pattern = re.compile(rf"^{prefix}_(\d{{4}})$")
    cols = [c for c in df.columns if pattern.match(c)]
    long_df = df[["iso3", "country"] + cols].melt(
        id_vars=["iso3", "country"], var_name="year_col", value_name=out_name
    )
    long_df["Year"] = long_df["year_col"].str.extract(r"(\d{4})").astype(int)
    long_df.drop(columns="year_col", inplace=True)
    return long_df

def prepare_real_data():
    if not os.path.exists(RAW_PATH):
        raise FileNotFoundError(
            f"Couldn't find {RAW_PATH}. Download it from UNDP's Data Center "
            f"(Documentation and downloads page) and save it there."
        )

    print("Loading raw UNDP dataset (this file is large, may take a moment)...")
    df = pd.read_csv(RAW_PATH, low_memory=False)

    hdi = extract_indicator(df, "hdi", "HDI")
    le = extract_indicator(df, "le", "Life Expectancy")
    eys = extract_indicator(df, "eys", "Expected Years of Schooling")
    mys = extract_indicator(df, "mys", "Mean Years of Schooling")
    gnipc = extract_indicator(df, "gnipc", "GNI per Capita")

    merged = (
        hdi.merge(le, on=["iso3", "country", "Year"])
           .merge(eys, on=["iso3", "country", "Year"])
           .merge(mys, on=["iso3", "country", "Year"])
           .merge(gnipc, on=["iso3", "country", "Year"])
    )

    merged.rename(columns={"country": "Country"}, inplace=True)
    merged.drop(columns=["iso3"], inplace=True)

    # Drop rows missing any of the 5 key values
    merged.dropna(subset=["HDI", "Life Expectancy", "Expected Years of Schooling",
                          "Mean Years of Schooling", "GNI per Capita"], inplace=True)

    # Label HDI category using official UNDP thresholds
    merged["HDI Category"] = merged["HDI"].apply(label_hdi_category)

    merged.to_csv(OUT_PATH, index=False)

    print(f"\nReal dataset prepared and saved to {OUT_PATH}")
    print(f"Total rows: {len(merged)}")
    print(f"Countries: {merged['Country'].nunique()}")
    print(f"Years covered: {merged['Year'].min()}–{merged['Year'].max()}")
    print("\nHDI Category distribution:")
    print(merged["HDI Category"].value_counts())

    return merged

if __name__ == "__main__":
    prepare_real_data()