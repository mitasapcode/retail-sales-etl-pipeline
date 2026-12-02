import pandas as pd


def extract_data():
    df = pd.read_csv(
        "data/raw/retail_sales_dataset.csv"
    )

    return df


if __name__ == "__main__":
    df = extract_data()
    df.to_csv("data/processed/extracted.csv", index=False)
    print(f"Extracted {len(df)} rows")