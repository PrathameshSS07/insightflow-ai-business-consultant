import plotly.express as px


ACCENT = "#4F46E5"


def style_chart(fig, color=ACCENT, horizontal=False):
    """
    Apply the InsightFlow chart style to a Plotly figure.

    Card headings carry the chart title, so in-figure titles and axis titles are
    cleared; one accent colour per chart, light grid, dollar ticks.
    """

    fig.update_layout(
        template=None,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, Segoe UI, sans-serif", size=12, color="#667085"),
        margin=dict(l=150 if horizontal else 4, r=12, t=6, b=4),
        title_text="",
        xaxis_title="",
        yaxis_title="",
        showlegend=False,
        height=300,
        barcornerradius=6,
        bargap=0.42,
        hoverlabel=dict(
            bgcolor="#101828",
            bordercolor="#101828",
            font=dict(family="Inter, sans-serif", size=12, color="#ffffff"),
        ),
        transition=dict(duration=300, easing="cubic-in-out"),
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False,
        linecolor="#E4E7EC",
        automargin=True,
        tickfont=dict(color="#667085", size=11.5),
        title_font=dict(size=1),
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#EEF0F6",
        zeroline=False,
        automargin=True,
        linecolor="rgba(0,0,0,0)",
        tickfont=dict(color="#667085", size=11.5),
        title_font=dict(size=1),
    )

    for trace in fig.data:

        if trace.type == "bar":
            trace.update(
                marker_color=color,
                marker_line_width=0,
                hovertemplate=(
                    "<b>%{y}</b><br>$%{x:,.0f}<extra></extra>"
                    if horizontal
                    else "<b>%{x}</b><br>$%{y:,.0f}<extra></extra>"
                ),
            )

        elif trace.type == "scatter":
            trace.update(
                line=dict(color=color, width=2.4),
                fill="tozeroy",
                fillcolor="rgba(79,70,229,.07)",
                hovertemplate="<b>%{x|%b %Y}</b><br>$%{y:,.0f}<extra></extra>",
            )

    if horizontal:
        fig.update_xaxes(tickformat="$,.2s", showgrid=True, gridcolor="#EEF0F6")
        fig.update_yaxes(showgrid=False)
    else:
        fig.update_yaxes(tickformat="$,.2s")

    return fig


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
        text_auto=".2s"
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
        text_auto=".2s"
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
        fig = px.line()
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
        y=sales_col
    )

    return fig


def top_products_chart(df, schema):
    """
    Create an interactive horizontal bar chart showing top 10 products by sales.
    """

    product_col = schema.get("product")
    sales_col = schema.get("sales")

    if not product_col or not sales_col or product_col not in df.columns or sales_col not in df.columns:
        fig = px.bar()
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
        orientation="h"
    )

    return fig
