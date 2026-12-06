# pyrefly: ignore [missing-import]
import pandas as pd
import streamlit as st

from utils.dataloader import load_data
from utils.analyzer import analyze_data
from utils.charts import (
    region_sales_chart,
    category_sales_chart,
    monthly_sales_chart,
    top_products_chart,
    style_chart,
)
from utils.schema_detector import detect_schema
from utils.context_builder import build_business_context
from utils.gemini_client import analyze_business
from utils.reports_formatter import format_executive_report
from utils.pdf_generator import generate_pdf

ACCENT = "#4F46E5"
TEAL = "#0E9488"

VIEW_DASHBOARD = "Dashboard"
VIEW_DATA = "Data preview"
VIEW_AI = "AI consultant"
VIEW_REPORT = "Report"
VIEW_OPTIONS = [VIEW_DASHBOARD, VIEW_DATA, VIEW_AI, VIEW_REPORT]

LABELS = {
    "sales": "Sales",
    "profit": "Profit",
    "date": "Date",
    "region": "Region",
    "category": "Category",
    "subcategory": "Sub-category",
    "product": "Product",
    "customer": "Customer",
    "quantity": "Quantity",
    "discount": "Discount",
}

# Page Configuration
st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="◆",
    layout="wide",
)

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

:root{
  --bg:#F6F7FB; --surface:#ffffff; --ink:#101828; --muted:#667085;
  --line:#E4E7EC; --accent:#4F46E5;
  --card-shadow:0 1px 2px rgba(16,24,40,.06), 0 8px 24px -14px rgba(16,24,40,.20);
}

html, body, [class*="css"], .stApp, .stApp p, .stApp span, .stApp div,
.stApp label, .stApp button, .stApp input, .stApp textarea {
  font-family:"Inter","Segoe UI",-apple-system,BlinkMacSystemFont,Roboto,sans-serif;
}
.stApp { background:var(--bg) !important; }

/* a global font-family breaks the Material icon ligature font — restore it */
.stApp [data-testid="stIconMaterial"],
.stApp [data-testid="stIconMaterial"] *{
  font-family:"Material Symbols Rounded" !important;
  font-size:18px !important; line-height:1 !important;
  letter-spacing:normal !important; text-transform:none !important;
}

/* strip Streamlit chrome */
header[data-testid="stHeader"] { display:none; }
[data-testid="stToolbar"] { display:none; }
[data-testid="stDecoration"] { display:none; }
footer { display:none; }
.stApp .block-container { max-width:1240px; padding:2.4rem 1.6rem 5rem; }

/* ---------- hero ---------- */
.if-hero{
  position:relative; overflow:hidden; border-radius:18px; padding:32px 36px; color:#fff;
  background:linear-gradient(105deg,#312E81 0%,#4F46E5 55%,#6D5AE6 100%);
  margin-bottom:8px;
}
.if-hero:after{
  content:""; position:absolute; right:-90px; top:-120px; width:340px; height:340px;
  border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.20),rgba(255,255,255,0) 68%);
}
.if-hero .brand{display:flex; align-items:center; gap:12px; font-size:13px;
  font-weight:600; letter-spacing:.14em; text-transform:uppercase;
  color:rgba(255,255,255,.92) !important}
.if-hero .mark{width:30px; height:30px; border-radius:9px;
  background:rgba(255,255,255,.18); display:grid; place-items:center; font-size:14px}
.if-hero h1{margin:16px 0 8px; font-size:33px; line-height:1.14;
  letter-spacing:-.022em; font-weight:700; color:#fff !important}
.if-hero p{margin:0; max-width:660px; font-size:15px; line-height:1.65;
  color:rgba(255,255,255,.86) !important}
.if-hero .badge{display:inline-block; margin-top:18px; padding:5px 12px;
  border-radius:999px; font-size:11px; font-weight:600; letter-spacing:.1em;
  text-transform:uppercase; background:rgba(255,255,255,.16);
  border:1px solid rgba(255,255,255,.24); color:#fff !important}
.if-caps{display:flex; flex-wrap:wrap; gap:8px; margin-top:20px}
.if-caps span{font-size:12.5px; padding:6px 11px; border-radius:8px;
  background:rgba(255,255,255,.12); border:1px solid rgba(255,255,255,.16);
  color:rgba(255,255,255,.95) !important}

/* ---------- section headers ---------- */
.if-sec{display:flex; align-items:baseline; justify-content:space-between;
  gap:12px; margin:30px 0 12px}
.if-sec h2{margin:0; font-size:18px; font-weight:650; letter-spacing:-.012em;
  color:var(--ink) !important}
.if-sec span{font-size:12.5px; color:var(--muted) !important}

/* ---------- empty state ---------- */
.if-empty{background:var(--surface); border:1px solid var(--line); border-radius:14px;
  padding:26px 28px; box-shadow:var(--card-shadow); text-align:center}
.if-empty .t{font-size:15px; font-weight:650; color:var(--ink) !important;
  margin-bottom:6px}
.if-empty p{font-size:13.5px; color:var(--muted) !important; margin:0 auto;
  max-width:520px; line-height:1.6}
.if-empty .steps{display:flex; flex-wrap:wrap; gap:8px; justify-content:center;
  margin-top:16px}
.if-empty .steps span{font-size:12px; font-weight:600; padding:6px 12px;
  border-radius:999px; background:#EEF2FF; color:#3730A3 !important}

/* ---------- dataset bar ---------- */
.if-data{display:flex; align-items:center; justify-content:space-between;
  gap:16px; flex-wrap:wrap; background:var(--surface); border:1px solid var(--line);
  border-radius:14px; padding:14px 18px; margin-bottom:20px;
  box-shadow:var(--card-shadow)}
.if-data .f{display:flex; align-items:center; gap:11px; font-size:13.5px;
  font-weight:600; color:var(--ink) !important}
.if-data .f i{font-style:normal; width:26px; height:26px; border-radius:8px;
  background:#E7F8F4; color:#0F766E !important; display:grid; place-items:center;
  font-size:9.5px; font-weight:700; letter-spacing:.04em}
.if-data .dim{color:var(--muted) !important; font-weight:500; font-size:12.5px}
.if-chips{display:flex; flex-wrap:wrap; gap:7px}
.if-chip{font-size:12px; font-weight:550; padding:5px 10px; border-radius:999px;
  border:1px solid; white-space:nowrap}
.if-chip.ok{background:#ECFDF3; border-color:#ABEFC6; color:#067647 !important}
.if-chip.no{background:#FEF3F2; border-color:#FECDCA; color:#B42318 !important}

/* ---------- view navigation (coloured tab bar) ---------- */
.stApp [class*="st-key-if_nav"]{margin:22px 0 16px !important}
.stApp [class*="st-key-if_nav"] [data-testid="stPills"],
.stApp [class*="st-key-if_nav"] [role="radiogroup"]{
  display:flex; flex-wrap:wrap; gap:4px; width:fit-content;
  background:linear-gradient(100deg,#312E81 0%,#4F46E5 60%,#6366F1 100%);
  padding:5px; border-radius:12px;
  box-shadow:0 12px 26px -20px rgba(49,46,129,.95);
}
.stApp [class*="st-key-if_nav"] button{
  background:transparent !important; border:none !important;
  border-radius:9px !important; padding:.46rem 1.05rem !important;
  min-height:0 !important; box-shadow:none !important;
}
.stApp [class*="st-key-if_nav"] button p{
  color:rgba(255,255,255,.80) !important; font-size:13px !important;
  font-weight:600 !important; letter-spacing:0 !important;
}
.stApp [class*="st-key-if_nav"] button:hover{background:rgba(255,255,255,.14) !important}
.stApp [class*="st-key-if_nav"] button:hover p{color:#fff !important}
.stApp [class*="st-key-if_nav"] button[data-testid$="Active"],
.stApp [class*="st-key-if_nav"] button[aria-checked="true"],
.stApp [class*="st-key-if_nav"] button[aria-pressed="true"]{
  background:#fff !important; box-shadow:0 1px 3px rgba(16,24,40,.24) !important;
}
.stApp [class*="st-key-if_nav"] button[data-testid$="Active"] p,
.stApp [class*="st-key-if_nav"] button[aria-checked="true"] p,
.stApp [class*="st-key-if_nav"] button[aria-pressed="true"] p{
  color:#4338CA !important;
}

/* ---------- metric cards ---------- */
.stApp div[data-testid="stMetric"]{
  background:var(--surface) !important; border:1px solid var(--line) !important;
  border-radius:14px !important; padding:18px 20px 16px !important;
  box-shadow:var(--card-shadow); height:100%;
}
.stApp [data-testid="stMetricLabel"],
.stApp [data-testid="stMetricLabel"] > div,
.stApp [data-testid="stMetricLabel"] p,
.stApp [data-testid="stMetricLabel"] label{
  font-size:11.5px !important; font-weight:600 !important; letter-spacing:.075em !important;
  text-transform:uppercase; color:var(--muted) !important; line-height:1.3 !important;
}
.stApp div[data-testid="stMetricValue"],
.stApp div[data-testid="stMetricValue"] > div{
  font-size:29px !important; font-weight:700 !important; letter-spacing:-.025em !important;
  color:var(--ink) !important; font-variant-numeric:tabular-nums;
  padding-top:2px;
}

/* ---------- cards (key-scoped containers) ---------- */
.stApp [class*="st-key-card_"]{
  background:var(--surface) !important; border:1px solid var(--line) !important;
  border-radius:14px !important; box-shadow:var(--card-shadow) !important;
  padding:16px 18px 10px !important;
}
.stApp [class*="st-key-card_"] h3{
  margin:0 0 2px !important; padding:0 !important; font-size:14.5px !important;
  font-weight:650 !important; letter-spacing:-.01em !important; color:var(--ink) !important;
}
.stApp [class*="st-key-card_"] [data-testid="stCaptionContainer"] p{
  font-size:12px !important; color:var(--muted) !important; margin:0 !important;
}
.stApp [class*="st-key-card_"] .if-card-empty{
  margin:14px 0 8px !important; padding:26px 18px !important;
  border:1px dashed var(--line) !important; border-radius:10px !important;
  background:#FBFCFF !important; text-align:center !important;
  font-size:12.5px !important; color:var(--muted) !important; line-height:1.6 !important;
}

/* ---------- controls ---------- */
.stApp [data-baseweb="input"], .stApp [data-baseweb="base-input"],
.stApp [data-baseweb="select"] > div{
  border-radius:9px !important; border-color:#D0D5DD !important;
  background:#fff !important;
}
.stApp [data-baseweb="tag"]{
  background:#EEF2FF !important; border:1px solid #C7D2FE !important;
  border-radius:7px !important;
}
.stApp [data-baseweb="tag"] span{color:#3730A3 !important; font-weight:600 !important;
  font-size:12px !important}
.stApp [data-testid="stWidgetLabel"] p{font-size:12px !important; font-weight:600 !important;
  color:var(--muted) !important; letter-spacing:.02em !important}

/* ---------- uploader ---------- */
.stApp [data-testid="stFileUploaderDropzone"]{
  background:var(--surface); border:1.5px dashed #C9CFDC; border-radius:14px;
  padding:22px 24px;
}
.stApp [data-testid="stFileUploaderDropzone"]:hover{border-color:var(--accent);
  background:#FCFCFF}
.stApp [data-testid="stFileUploaderDropzoneInstructions"] span{
  font-size:12.5px !important; font-weight:500 !important; color:var(--muted) !important;
}
.stApp [data-testid="stFileUploaderDropzoneInstructions"] small{
  font-size:12.5px !important; color:var(--muted) !important;
}
.stApp [data-testid="stFileUploaderDropzone"] button{
  background:var(--accent) !important; color:#fff !important; border:none !important;
  border-radius:9px !important; font-weight:600 !important; padding:.5rem 1.1rem !important;
}
.stApp [data-testid="stFileUploaderDropzone"] button p{color:#fff !important}

/* ---------- buttons ---------- */
.stApp .stButton > button, .stApp .stDownloadButton > button{
  background:var(--accent); color:#fff; border:none; border-radius:10px;
  padding:.62rem 1.25rem; font-weight:600; font-size:14px;
  box-shadow:0 1px 2px rgba(16,24,40,.10); transition:background .15s ease;
}
.stApp .stButton > button:hover, .stApp .stDownloadButton > button:hover{
  background:#4338CA; color:#fff; border:none;
}
.stApp .stButton > button p, .stApp .stDownloadButton > button p{
  color:#fff !important; font-size:14px !important; font-weight:600 !important;
}

/* red reset button, pinned to the top-right of the filter card */
.stApp [class*="st-key-reset_slot"] .stButton > button{
  background:#DC2626 !important; color:#fff !important; border:none !important;
  border-radius:9px !important; box-shadow:0 1px 2px rgba(220,38,38,.30) !important;
  padding:.5rem .9rem !important; font-size:12.5px !important;
}
.stApp [class*="st-key-reset_slot"] .stButton > button:hover{
  background:#B91C1C !important; color:#fff !important;
}
.stApp [class*="st-key-reset_slot"] .stButton > button p{
  color:#fff !important; font-size:12.5px !important; font-weight:600 !important;
}

/* ---------- tables & alerts ---------- */
.stApp div[data-testid="stDataFrame"]{border:1px solid var(--line); border-radius:12px;
  overflow:hidden; background:#fff; box-shadow:var(--card-shadow)}
.stApp div[data-testid="stAlert"]{border-radius:12px; border:1px solid var(--line);
  font-size:13.5px}
.stApp div[data-testid="stAlert"] p{font-size:13.5px !important}

/* ---------- report typography ---------- */
.stApp [class*="st-key-card_ai"] h1,
.stApp [class*="st-key-card_report"] h1{font-size:21px !important;
  letter-spacing:-.02em !important; color:var(--ink) !important; margin-top:18px !important}
.stApp [class*="st-key-card_ai"] h2,
.stApp [class*="st-key-card_report"] h2,
.stApp [class*="st-key-card_ai"] h3,
.stApp [class*="st-key-card_report"] h3{font-size:16px !important; color:var(--ink) !important;
  letter-spacing:-.01em !important}
.stApp [class*="st-key-card_ai"] li,
.stApp [class*="st-key-card_report"] li{font-size:14px !important; line-height:1.7 !important}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# Header
st.markdown(
    """
    <div class="if-hero">
      <div class="brand"><span class="mark">◆</span> InsightFlow AI</div>
      <h1>Your AI business consultant</h1>
      <p>Upload a sales dataset and get performance analysis, interactive charts
      and an executive report written by AI.</p>
      <div class="badge">MVP · Version 1.0</div>
      <div class="if-caps">
        <span>Sales performance</span><span>Profit insights</span>
        <span>Interactive charts</span><span>AI recommendations</span>
        <span>Executive report</span>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# Upload Business Dataset
# -----------------------------
st.markdown(
    '<div class="if-sec"><h2>Upload your business data</h2>'
    '<span>CSV · columns detected automatically</span></div>',
    unsafe_allow_html=True,
)

uploaded_file = st.file_uploader(
    "Upload a CSV file",
    type=["csv"],
    label_visibility="collapsed",
)

if uploaded_file is None:
    st.markdown(
        """
        <div class="if-empty">
          <div class="t">No dataset loaded yet</div>
          <p>Drop a CSV above to switch the dashboard on. Sales, profit, date,
          region, category and product columns are detected automatically, so
          any well-formed sales export works.</p>
          <div class="steps">
            <span>1 · Upload CSV</span>
            <span>2 · Filter the dashboard</span>
            <span>3 · Generate the AI report</span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

df = load_data(uploaded_file)

if df is None:
    st.stop()

schema = detect_schema(df)
total_metrics = analyze_data(df, schema)

chips = "".join(
    f'<span class="if-chip {"ok" if column else "no"}">'
    f'{"✓" if column else "✕"} {LABELS[concept]}</span>'
    for concept, column in schema.items()
)

st.markdown(
    f"""
    <div class="if-data">
      <div class="f"><i>CSV</i>
        <span>{uploaded_file.name}&nbsp;
          <span class="dim">{len(df):,} rows · {len(df.columns)} columns</span>
        </span>
      </div>
      <div class="if-chips">{chips}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------
# View navigation — sits above the filters
# -----------------------------
with st.container(key="if_nav"):
    view_tab = st.pills(
        "View",
        VIEW_OPTIONS,
        default=VIEW_DASHBOARD,
        key="view_tab",
        label_visibility="collapsed",
    )

if view_tab is None:
    view_tab = VIEW_DASHBOARD

# -----------------------------
# Filters
# -----------------------------
date_col = schema.get("date")
region_col = schema.get("region")
category_col = schema.get("category")

work = df.copy()
dmin = dmax = None

if date_col:
    parsed = pd.to_datetime(work[date_col], errors="coerce")
    if parsed.isna().mean() > 0.5:
        parsed = pd.to_datetime(work[date_col], dayfirst=True, errors="coerce")
    work["_if_date"] = parsed
    if parsed.notna().any():
        dmin, dmax = parsed.min(), parsed.max()

regions = sorted(df[region_col].dropna().astype(str).unique().tolist()) if region_col else []
categories = sorted(df[category_col].dropna().astype(str).unique().tolist()) if category_col else []

DATE_DEFAULT = (dmin.date(), dmax.date()) if dmin is not None else None

# A new upload must not inherit filters from the previous dataset
dataset_key = f"{uploaded_file.name}:{len(df)}:{len(df.columns)}"
if st.session_state.get("_if_dataset_key") != dataset_key:
    st.session_state["_if_dataset_key"] = dataset_key
    for _key in ("f_dates", "f_regions", "f_categories"):
        st.session_state.pop(_key, None)

# Seed the date filter once; the widget then owns its own state
if DATE_DEFAULT and "f_dates" not in st.session_state:
    st.session_state["f_dates"] = DATE_DEFAULT


def _reset():
    st.session_state["f_regions"] = []
    st.session_state["f_categories"] = []
    if DATE_DEFAULT:
        st.session_state["f_dates"] = DATE_DEFAULT


def _md(text):
    """Escape dollar signs so Streamlit's LaTeX renderer leaves money as text."""
    return text.replace("$", "\\$")


def _empty_state(message):
    st.markdown(f'<div class="if-card-empty">{message}</div>', unsafe_allow_html=True)


with st.container(key="card_filters"):
    head_left, head_right = st.columns([5, 1], gap="small", vertical_alignment="top")

    with head_left:
        st.markdown("### Filters")
        st.caption(
            "Every number, chart and table below recalculates as you narrow the data"
        )

    with head_right:
        with st.container(key="reset_slot"):
            st.button("Reset", on_click=_reset, key="btn_reset", width="stretch")

    widths = ([1.7] if DATE_DEFAULT else []) + ([1.25] if regions else [])
    widths += [1.25] if categories else []
    fcols = st.columns(widths or [1], gap="medium")
    _i = 0

    date_sel = None
    if DATE_DEFAULT:
        with fcols[_i]:
            date_sel = st.date_input(
                "Date range",
                key="f_dates",
                format="MM/DD/YYYY",
            )
        _i += 1

    sel_regions = []
    if regions:
        with fcols[_i]:
            sel_regions = st.multiselect(
                LABELS["region"],
                regions,
                key="f_regions",
                placeholder="All regions — pick one or several",
            )
        _i += 1

    sel_categories = []
    if categories:
        with fcols[_i]:
            sel_categories = st.multiselect(
                LABELS["category"],
                categories,
                key="f_categories",
                placeholder="All categories",
            )
        _i += 1

# Apply filters
mask = pd.Series(True, index=work.index)

if DATE_DEFAULT and isinstance(date_sel, (list, tuple)) and len(date_sel) == 2:
    start, end = date_sel
    mask &= work["_if_date"].between(
        pd.Timestamp(start),
        pd.Timestamp(end) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1),
    )
elif DATE_DEFAULT and date_sel is not None:
    mask &= work["_if_date"].notna()

if sel_regions and region_col:
    mask &= work[region_col].astype(str).isin(sel_regions)

if sel_categories and category_col:
    mask &= work[category_col].astype(str).isin(sel_categories)

view = work[mask]

if view.empty:
    st.warning("No rows match these filters. Widen the date range or clear a selection.")
    st.stop()

metrics = analyze_data(view, schema)

# ---------------- DASHBOARD ----------------
if view_tab == VIEW_DASHBOARD:

    share = 0.0
    if schema["sales"] and total_metrics.get("Total Sales"):
        share = metrics["Total Sales"] / total_metrics["Total Sales"] * 100

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    with col1:
        st.metric("Total sales", f"${metrics['Total Sales']:,.0f}")

    with col2:
        st.metric("Total profit", f"${metrics.get('Total Profit', 0):,.0f}")

    with col3:
        st.metric("Total orders", f"{metrics['Total Orders']:,}")

    with col4:
        st.metric("Units sold", f"{metrics['Total Quantity']:,}")

    st.caption(
        f"Showing {len(view):,} of {len(df):,} rows · {share:.0f}% of all sales · "
        "narrow it further with the filters above"
    )

    left, right = st.columns(2, gap="medium")

    with left:
        with st.container(key="card_region"):
            st.markdown("### Sales by region")
            if schema["region"] and schema["sales"]:
                st.caption("Total revenue, all orders — hover a bar for the figure")
                st.plotly_chart(
                    style_chart(region_sales_chart(view, schema)),
                    width="stretch",
                    config={"displayModeBar": False},
                )
            else:
                _empty_state(
                    "No region column in this dataset — add one to compare territories."
                )

    with right:
        with st.container(key="card_category"):
            st.markdown("### Sales by category")
            if schema["category"] and schema["sales"]:
                st.caption("Revenue share across product lines")
                st.plotly_chart(
                    style_chart(category_sales_chart(view, schema), TEAL),
                    width="stretch",
                    config={"displayModeBar": False},
                )
            else:
                _empty_state(
                    "No category column in this dataset — add one to split revenue by product line."
                )

    with st.container(key="card_monthly"):
        st.markdown("### Monthly sales trend")
        if schema["date"] and schema["sales"]:
            st.caption("Revenue by month — hover for exact values")
            st.plotly_chart(
                style_chart(monthly_sales_chart(view, schema)),
                width="stretch",
                config={"displayModeBar": False},
            )
        else:
            _empty_state(
                "No date column in this dataset — add one to see how revenue moves month to month."
            )

    with st.container(key="card_products"):
        st.markdown("### Top 10 products by sales")
        if schema["product"] and schema["sales"]:
            st.caption("Highest revenue products")
            st.plotly_chart(
                style_chart(top_products_chart(view, schema), horizontal=True),
                width="stretch",
                config={"displayModeBar": False},
            )
        else:
            _empty_state(
                "No product column in this dataset — add one to rank your best sellers."
            )

# ---------------- DATA PREVIEW ----------------
if view_tab == VIEW_DATA:

    with st.container(key="card_table"):
        st.markdown("### Dataset preview")
        st.caption(
            f"{len(view):,} of {len(df):,} rows · {len(df.columns)} columns · "
            "click a header to sort"
        )

        table = view.drop(columns=["_if_date"], errors="ignore")
        st.dataframe(table, width="stretch", height=460)

        st.download_button(
            "Download filtered CSV",
            data=table.to_csv(index=False).encode("utf-8"),
            file_name="InsightFlow_filtered_data.csv",
            mime="text/csv",
        )

# ---------------- AI CONSULTANT ----------------
if view_tab == VIEW_AI:

    with st.container(key="card_ai"):
        st.markdown("### AI business analysis")
        st.caption(
            "Sends the metrics of the current selection to Gemini and returns a "
            "written consultant report."
        )

        run_ai = st.button("Analyze business with AI")

    if run_ai:
        with st.spinner("Analyzing your business..."):
            try:
                context = build_business_context(metrics, schema)
                response = analyze_business(context)
                executive_report = format_executive_report(metrics, response)

                st.session_state["executive_report"] = executive_report

                st.markdown(_md(response))

                st.download_button(
                    "Download AI report",
                    data=response,
                    file_name="InsightFlow_AI_Report.txt",
                    mime="text/plain",
                )
            except Exception as e:
                st.error(f"Error during analysis: {str(e)}")

    elif "executive_report" not in st.session_state:
        st.caption(
            "No analysis yet. Run it once and the report is also available as a "
            "PDF in the Report tab."
        )

# ---------------- REPORT ----------------
if view_tab == VIEW_REPORT:

    with st.container(key="card_report"):
        st.markdown("### Executive business report")
        st.caption("Generated from the AI analysis · download as PDF")

        if "executive_report" in st.session_state:

            pdf_path = generate_pdf(
                metrics,
                st.session_state["executive_report"],
                schema=schema,
                dataset_name=uploaded_file.name,
            )

            st.markdown(_md(st.session_state["executive_report"]))

            with open(pdf_path, "rb") as pdf_file:
                st.download_button(
                    "Download PDF report",
                    data=pdf_file,
                    file_name="InsightFlow_Executive_Report.pdf",
                    mime="application/pdf",
                )

        else:
            st.caption(
                "Run the AI analysis first — the executive report is written from "
                "the metrics you are currently viewing."
            )
