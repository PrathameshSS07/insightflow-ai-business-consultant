# pyrefly: ignore [missing-import]
import streamlit as st

from utils.dataloader import load_data
from utils.analyzer import analyze_data
from utils.charts import (
    region_sales_chart,
    category_sales_chart,
    monthly_sales_chart,
    top_products_chart,
)
from utils.schema_detector import detect_schema
from utils.context_builder import build_business_context
from utils.gemini_client import analyze_business
from utils.reports_formatter import format_executive_report
from utils.pdf_generator import generate_pdf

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

             if schema["region"] and schema["sales"]:
                fig = region_sales_chart(df, schema)
                st.plotly_chart(fig, use_container_width=True)
             else:
                st.info("This dataset doesn't contain Region information.")
     
             st.divider()

             st.subheader("📦 Sales by Category")

             if schema["category"] and schema["sales"]:
                fig = category_sales_chart(df, schema)
                st.plotly_chart(fig, use_container_width=True)
             else:
                st.info("This dataset doesn't contain Category information.")
        
             st.divider()

             st.subheader("📈 Monthly Sales Trend")

             if schema["date"] and schema["sales"]:
                fig = monthly_sales_chart(df, schema)
                st.plotly_chart(fig, use_container_width=True)
             else:
                st.info("This dataset doesn't contain Date information.")

             st.divider()

             st.subheader("📦 Top 10 Products by Sales")

             if schema["product"] and schema["sales"]:
                fig = top_products_chart(df, schema)
                st.plotly_chart(fig, use_container_width=True)
             else:
                st.info("This dataset doesn't contain Product information.")



    # ---------------- DATA PREVIEW ----------------
    with tab2:

        st.subheader("📄 Dataset Preview")
        st.dataframe(df)

    # ---------------- AI CONSULTANT ----------------
    with tab3:
        if st.button("🤖 Analyze Business with AI"):
            with st.spinner("Analyzing your business..."):
                try:
                    context = build_business_context(metrics, schema)
                    response = analyze_business(context)
                    executive_report = format_executive_report(metrics, response)

                    st.session_state["executive_report"] = executive_report

                    st.markdown("## 📊 AI Business Report")
                    st.markdown(response)

                    st.download_button(
                        label="📥 Download AI Report",
                        data=response,
                        file_name="InsightFlow_AI_Report.txt",
                        mime="text/plain"
                    )
                except Exception as e:
                    st.error(f"Error during analysis: {str(e)}")

    # ---------------- REPORT ----------------
    with tab4:
        st.subheader("📄 Executive Business Report")

        if "executive_report" in st.session_state:

            st.markdown(st.session_state["executive_report"])

            pdf_path = generate_pdf(
                metrics,
                st.session_state["executive_report"]
            )

            with open(pdf_path, "rb") as pdf_file:
                st.download_button(
                    label="📄 Download PDF Report",
                    data=pdf_file,
                    file_name="InsightFlow_Executive_Report.pdf",
                    mime="application/pdf"
                )
        else:
         st.info("Run AI analysis first to generate the executive report.")