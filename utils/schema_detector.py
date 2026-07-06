"""
Schema Detection Engine
InsightFlow AI
"""

import re


BUSINESS_SCHEMA = {
    "sales": [
        "sales",
        "weekly_sales",
        "monthly_sales",
        "revenue",
        "income",
        "turnover",
        "amount"
    ],

    "profit": [
        "profit",
        "net profit",
        "gross profit",
        "margin"
    ],

    "date": [
        "date",
        "order date",
        "invoice date",
        "transaction date",
        "ship date"
    ],

    "region": [
        "region",
        "territory",
        "zone",
        "area"
    ],

    "category": [
        "category",
        "department",
        "product category"
    ],

    "subcategory": [
        "subcategory",
        "sub category",
        "sub-category",
        "sub_category",
    ],

    "product": [
        "product",
        "product name",
        "item"
    ],

    "customer": [
        "customer",
        "customer name",
        "client"
    ],

    "quantity": [
        "quantity",
        "qty",
        "units"
    ],

    "discount": [
        "discount",
        "discount percent"
    ]
}


def normalize(text):
    text = text.lower()
    text = re.sub(r"[_-]", " ", text)
    return text.strip()


def detect_schema(df):

    detected = {}

    columns = list(df.columns)

    for concept, keywords in BUSINESS_SCHEMA.items():

        detected[concept] = None

        for column in columns:

            normalized_column = normalize(column)

            for keyword in keywords:

                if keyword in normalized_column:
                    detected[concept] = column
                    break

            if detected[concept]:
                break

    return detected