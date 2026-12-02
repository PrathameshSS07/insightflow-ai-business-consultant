import pandas as pd


def analyze_data(df, schema):

    metrics = {}

    # Sales
    if schema["sales"]:
        metrics["Total Sales"] = df[schema["sales"]].sum()

    else:
        metrics["Total Sales"] = 0

    # Profit
    if schema["profit"]:
        profit = df[schema["profit"]].sum()

        metrics["Total Profit"] = profit

    else:
        metrics["Total Profit"] = 0

    # Quantity
    if schema["quantity"]:
        metrics["Total Quantity"] = df[schema["quantity"]].sum()

    else:
        metrics["Total Quantity"] = 0

    metrics["Total Orders"] = len(df)

    return metrics