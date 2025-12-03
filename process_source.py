import pandas as pd
from pathlib import Path


def calculate_totals(input_path="source.csv", output_path="result.csv"):
    df = pd.read_csv(Path(input_path))

    df["Datetime"] = pd.to_datetime(df["Datetime"]) + pd.Timedelta(hours=6)

    product_a = df[df["Name"] == "ProductA"][["Datetime", "Price"]].rename(
        columns={"Price": "Price_A"}
    )
    df = df.merge(product_a, on="Datetime", how="left")

    def calc_total(row):
        if row["Name"] == "ProductA":
            price = row["Price"]
        else:
            price = row["Price"] - row["Price_A"]

        if row["Purity"] == "Impure":
            price *= 0.75

        return row["Amount"] * price

    df["total"] = df.apply(calc_total, axis=1)
    df["total"] = df["total"].round(2)
    df[["Name", "Datetime", "Amount", "Price", "Purity", "total"]].to_csv(
        output_path, index=False
    )


if __name__ == "__main__":
    calculate_totals()

