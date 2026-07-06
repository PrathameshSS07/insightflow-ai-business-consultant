import plotly.express as px


def region_sales_chart(df, schema):
    """
    Create an interactive bar chart showing total sales by region.
    """

    region_col = schema["region"]
    sales_col = schema["sales"]
    

    region_sales = (
    df.groupby(region_col)[sales_col]
    .sum()
    .reset_index()
)

    fig = px.bar(
        region_sales,
        x=region_col,
        y=sales_col,
        title="🌍 Sales by Region",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Region",
        yaxis_title="Total Sales",
        template="plotly_white"
    )

    return fig



def category_sales_chart(df, schema):

    category_col = schema["category"]
    sales_col = schema["sales"]

    category_sales = (
        df.groupby(category_col)[sales_col]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        category_sales,
        x=category_col,
        y=sales_col,
        title="📦 Sales by Category",
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Category",
        yaxis_title="Total Sales",
        template="plotly_white"
    )

    return fig


def monthly_sales_chart(df, schema):
    """
    Create an interactive line chart showing monthly sales trends.
    """
    import pandas as pd

    date_col = schema.get("date")
    sales_col = schema.get("sales")

    if not date_col or not sales_col or date_col not in df.columns or sales_col not in df.columns:
        fig = px.line(title="Monthly Sales Trend")
        fig.update_layout(
            xaxis_title="Month",
            yaxis_title="Total Sales",
            template="plotly_white"
        )
        return fig

    df_copy = df.copy()
    def parse_dates(series):
        parsed = pd.to_datetime(series, errors="coerce")

        if parsed.isna().mean() > 0.5:
            parsed = pd.to_datetime(
               series,
               dayfirst=True,
               errors="coerce"
            )

        return parsed

    df_copy[date_col] = parse_dates(df_copy[date_col])
       
    # Remove rows whose dates couldn't be parsed
    df_copy = df_copy.dropna(subset=[date_col])

    monthly_sales = (
        df_copy
        .groupby(pd.Grouper(key=date_col, freq="MS"))[sales_col]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly_sales,
        x=date_col,
        y=sales_col,
        title="Monthly Sales Trend"
    )


    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Total Sales",
        template="plotly_white"
    )

    return fig


def top_products_chart(df, schema):
    """
    Create an interactive horizontal bar chart showing top 10 products by sales.
    """

    product_col = schema.get("product")
    sales_col = schema.get("sales")

    if not product_col or not sales_col or product_col not in df.columns or sales_col not in df.columns:
        fig = px.bar(title="Top 10 Products by Sales")
        fig.update_layout(
            xaxis_title="Total Sales",
            yaxis_title="Product",
            template="plotly_white"
        )
        return fig

    top_products = (
        df.groupby(product_col)[sales_col]
        .sum()
        .reset_index()
        .sort_values(by=sales_col, ascending=False)
        .head(10)
    )

    # Reverse so the highest sales product is plotted at the top of the horizontal bar chart
    top_products = top_products.iloc[::-1]

    fig = px.bar(
        top_products,
        x=sales_col,
        y=product_col,
        orientation="h",
        title="Top 10 Products by Sales"
    )

    fig.update_layout(
        xaxis_title="Total Sales",
        yaxis_title="Product",
        template="plotly_white"
    )

    return fig