import pandas as pd


def load_data(path):
    df = pd.read_csv(path)
    return df


def clean_data(df):

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove empty rows
    df = df.dropna(how="all")

    return df