import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression

st.set_page_config(page_title="SmartSpend AI", page_icon="💡", layout="wide")

st.markdown("""
<style>
/* Main dashboard background */
.stApp {
    background: linear-gradient(135deg, #080f1e, #101b30, #0b1726);
    color: #f1f5f9;
}

/* Header */
[data-testid="stHeader"] {
    background: transparent;
}

/* Main title section */
.hero {
    padding: 2rem;
    border-radius: 20px;
    color: #ffffff;
    background: linear-gradient(110deg, #111c35, #164e83, #087e80);
    margin-bottom: 1.5rem;
    border: 1px solid #294765;
    box-shadow: 0 12px 35px rgba(0, 0, 0, .25);
}

.hero h1 {
    font-size: 2.4rem;
    margin-bottom: .4rem;
    color: #ffffff;
}

.hero p {
    color: #dbeafe;
    font-size: 1rem;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #17243a;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #293c58;
    box-shadow: 0 5px 20px rgba(0, 0, 0, .2);
}

div[data-testid="stMetric"] label {
    color: #a9bdd6;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #5eead4;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #101c30;
    border-right: 1px solid #263a55;
}

/* General text */
.stMarkdown, .stText, p, label {
    color: #e2e8f0;
}

/* Section headings */
h1, h2, h3 {
    color: #f8fafc;
}

/* Information boxes */
.note {
    background: #142e45;
    padding: 1rem;
    border-radius: 12px;
    color: #a5f3fc;
    border: 1px solid #24546a;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #293c58;
    border-radius: 12px;
}

/* Buttons */
.stDownloadButton button {
    background: #0f766e;
    color: white;
    border: none;
    border-radius: 10px;
    padding: .6rem 1rem;
}

.stDownloadButton button:hover {
    background: #14b8a6;
    color: #071521;
}

/* Muted text */
.small-muted {
    color: #94a3b8;
    font-size: .88rem;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <h1>💡 SmartSpend AI</h1>
  <p>Your personal spending insights dashboard — understand patterns, explore categories, and estimate next month's spending.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("⚙️ Your data")
    st.write("Upload a CSV or explore the included demo data.")
    uploaded = st.file_uploader("Upload transactions (CSV)", type=["csv"])
    st.caption("Required columns: date, category, amount_lkr")
    st.divider()
    st.markdown("**Privacy first**")
    st.caption("This app processes your file locally when you run it on your own computer. The included file contains synthetic demo data.")

@st.cache_data
def load_demo():
    return pd.read_csv("sample_transactions.csv")

try:
    raw = pd.read_csv(uploaded) if uploaded is not None else load_demo()
except Exception as e:
    st.error(f"Could not read the CSV: {e}")
    st.stop()

required = {"date", "category", "amount_lkr"}
if not required.issubset(raw.columns):
    st.error("Your CSV needs these columns: date, category, amount_lkr.")
    st.stop()

data = raw.copy()
data["date"] = pd.to_datetime(data["date"], errors="coerce")
data["amount_lkr"] = pd.to_numeric(data["amount_lkr"], errors="coerce")
data["category"] = data["category"].astype(str).str.strip()
data = data.dropna(subset=["date", "amount_lkr", "category"])
data = data[data["amount_lkr"] >= 0]
if data.empty:
    st.warning("No valid transactions found. Check the date and amount columns.")
    st.stop()

data["month"] = data["date"].dt.to_period("M").astype(str)
min_date, max_date = data["date"].min().date(), data["date"].max().date()
with st.sidebar:
    date_range = st.date_input("Date range", value=(min_date, max_date),
                               min_value=min_date, max_value=max_date)
if isinstance(date_range, tuple) and len(date_range) == 2:
    view = data[(data["date"].dt.date >= date_range[0]) & (data["date"].dt.date <= date_range[1])].copy()
else:
    view = data.copy()
if view.empty:
    st.info("No transactions in this date range.")
    st.stop()

total = view["amount_lkr"].sum()
average = view.groupby("month")["amount_lkr"].sum().mean()
top_cat = view.groupby("category")["amount_lkr"].sum().idxmax()
txn_count = len(view)

m1, m2, m3, m4 = st.columns(4)
m1.metric("Total spending", f"LKR {total:,.0f}")
m2.metric("Monthly average", f"LKR {average:,.0f}")
m3.metric("Top category", top_cat)
m4.metric("Transactions", f"{txn_count:,}")

st.markdown("### 📊 Your spending at a glance")
left, right = st.columns([1.05, 1])
by_cat = view.groupby("category", as_index=False)["amount_lkr"].sum().sort_values("amount_lkr", ascending=False)
with left:
    fig = px.pie(by_cat, values="amount_lkr", names="category", hole=.62,
                 title="Where your money goes", color_discrete_sequence=px.colors.qualitative.Safe)
    fig.update_traces(textposition="inside", textinfo="percent")
    fig.update_layout(margin=dict(t=55,b=10,l=10,r=10), legend_title="")
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
with right:
    monthly = view.groupby("month", as_index=False)["amount_lkr"].sum().sort_values("month")
    fig2 = px.bar(monthly, x="month", y="amount_lkr", title="Monthly spending",
                  labels={"month":"Month","amount_lkr":"Spending (LKR)"},
                  color="amount_lkr", color_continuous_scale="Blues")
    fig2.update_layout(coloraxis_showscale=False, margin=dict(t=55,b=10,l=10,r=10))
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("### 🤖 AI spending estimate")
all_monthly = data.groupby("month", as_index=False)["amount_lkr"].sum().sort_values("month")
if len(all_monthly) >= 3:
    x = np.arange(len(all_monthly)).reshape(-1, 1)
    y = all_monthly["amount_lkr"].to_numpy()
    model = LinearRegression().fit(x, y)
    next_value = max(0, float(model.predict([[len(all_monthly)]])[0]))
    score = model.score(x, y) if len(all_monthly) > 1 else np.nan
    p1, p2 = st.columns([1,2])
    with p1:
        st.metric("Estimated next-month spending", f"LKR {next_value:,.0f}")
        st.caption("A simple linear regression estimate based on monthly totals.")
    with p2:
        st.markdown('<div class="note"><b>How to read this:</b> This is an educational estimate, not a guarantee. Real spending can change because of school, travel, bills, or unexpected events.</div>', unsafe_allow_html=True)
        st.caption(f"Model R² on available history: {score:.2f}. With very little history, this score can be unstable.")
else:
    st.info("Add at least 3 different months of transactions to see the machine-learning estimate.")

st.markdown("### 🔎 Category insights")
if len(by_cat):
    biggest = by_cat.iloc[0]
    st.write(f"Your highest-spending category in this date range is **{biggest['category']}** "
             f"at **LKR {biggest['amount_lkr']:,.0f}**.")
    st.dataframe(by_cat.rename(columns={"category":"Category","amount_lkr":"Total (LKR)"}),
                 use_container_width=True, hide_index=True)

with st.expander("View cleaned transaction data"):
    st.dataframe(view.sort_values("date", ascending=False), use_container_width=True, hide_index=True)

csv = view.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download filtered transactions", csv, "smartspend_filtered.csv", "text/csv")

st.divider()
st.markdown('<p class="small-muted">Built with Python, Pandas, Plotly, Streamlit and Scikit-learn • SmartSpend AI student portfolio project</p>', unsafe_allow_html=True)
