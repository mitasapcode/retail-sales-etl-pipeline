import pandas as pd
from sqlalchemy import create_engine


def load_data(df):

    engine = create_engine(
        "mysql+pymysql://retail_user:retail123@localhost/retail_sales_db"
    )

    df.to_sql(
        name="retail_sales",
        con=engine,
        if_exists="replace",
        index=False
    )


if __name__ == "__main__":
    df = pd.read_csv("data/processed/transformed.csv")
    load_data(df)
    print(f"Loaded {len(df)} rows to MySQL")