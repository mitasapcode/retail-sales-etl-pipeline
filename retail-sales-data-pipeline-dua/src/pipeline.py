from extract import extract_data
from transform import transform_data
from load import load_data


def main():

    print("Extracting data...")
    df = extract_data()

    print("Transforming data...")
    df_clean = transform_data(df)

    print("Loading data...")
    load_data(df_clean)

    print("Pipeline completed!")


if __name__ == "__main__":
    main()