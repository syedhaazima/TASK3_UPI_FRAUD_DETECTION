import pandas as pd


def fraud_summary(df):

    total_transactions = len(df)

    fraud_transactions = df["is_fraud"].sum()

    fraud_rate = (fraud_transactions / total_transactions) * 100

    return {
        "Total Transactions": total_transactions,
        "Fraud Transactions": fraud_transactions,
        "Fraud Rate": round(fraud_rate,2)
    }


def fraud_by_column(df, column):

    result = (
        df.groupby(column)["is_fraud"]
        .mean()
        .sort_values(ascending=False)
        * 100
    )

    return result.round(2)
    