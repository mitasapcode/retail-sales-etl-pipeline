import pandas as pd


def transform_data(df):

    # ubah date menjadi datetime
    df["Date"] = pd.to_datetime(df["Date"])

    # hapus duplicate
    df = df.drop_duplicates()

    # rapikan nama kolom
    df.columns = (
        df.columns
        .str.lower()
        .str.replace(" ", "_")
    )

    return df


if __name__ == "__main__":
    df = pd.read_csv("data/processed/extracted.csv")
    df_clean = transform_data(df)
    df_clean.to_csv("data/processed/transformed.csv", index=False)
    print(f"Transformed {len(df_clean)} rows")