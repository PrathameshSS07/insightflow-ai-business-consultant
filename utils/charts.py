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