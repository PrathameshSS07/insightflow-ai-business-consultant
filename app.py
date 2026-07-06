# pyrefly: ignore [missing-import]
import streamlit as st

from utils.dataloader import load_data
from utils.analyzer import analyze_data
from utils.charts import region_sales_chart, category_sales_chart
from utils.schema_detector import detect_schema

# Page Configuration
st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="📊",
    layout="wide"
)

# Header
st.title("📊 InsightFlow AI")
st.subheader("Your AI Business Consultant")

st.markdown("""
Welcome to **InsightFlow AI**.

Analyze your business data with AI and receive:

- 📈 Sales Performance Analysis
- 💰 Profit Insights
- 📊 Interactive Charts
- 🤖 AI Business Recommendations
- 📄 Executive Business Report
""")

st.info("🚀 MVP Version 1.0")
# -----------------------------
# Upload Business Dataset
# -----------------------------

st.header("📂 Upload Your Business Data")

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"]
)


if uploaded_file is not None:
    st.success("✅ File uploaded successfully!")

    df = load_data(uploaded_file)

    if df is not None:
        schema = detect_schema(df)

    # Create Tabs
        tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Dashboard",
        "📄 Data Preview",
        "🤖 AI Consultant",
        "📄 Report"
    ])

    # ---------------- DASHBOARD ----------------
        with tab1:

         st.subheader("🧠 Dataset Intelligence")

         with st.expander("View Detected Business Fields", expanded=True):

             for concept, column in schema.items():

                 if column:
                     st.success(f"{concept.title()} → {column}")
                 else:
                     st.warning(f"{concept.title()} → Not Found")

        metrics = analyze_data(df, schema)

        st.subheader("📊 Business Summary")

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                "💰 Total Sales",
                f"${metrics['Total Sales']:,.2f}"
            )

            st.metric(
                "📦 Total Quantity",
                metrics["Total Quantity"]
            )

        with col2:
            st.metric(
                "📈 Total Profit",
                f"${metrics['Total Profit']:,.2f}"
            )

            st.metric(
                "🛒 Total Orders",
                metrics["Total Orders"]
            )
        st.divider()

        st.subheader("🌍 Regional Sales Performance")

        fig = region_sales_chart(df, schema)
        st.plotly_chart(fig, use_container_width=True)
        st.divider()

        st.subheader("📦 Sales by Category")

        fig = category_sales_chart(df, schema)

        st.plotly_chart(fig, use_container_width=True)


    # ---------------- DATA PREVIEW ----------------
    with tab2:

        st.subheader("📄 Dataset Preview")
        st.dataframe(df)

    # ---------------- AI CONSULTANT ----------------
    with tab3:

        st.info("🤖 Gemini AI Consultant coming soon...")

    # ---------------- REPORT ----------------
    with tab4:

        st.info("📄 Executive Report coming soon...")
