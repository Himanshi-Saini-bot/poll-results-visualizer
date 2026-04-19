import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Poll Results Visualizer",
    layout="wide",
    page_icon="📊"
)

# -----------------------------
# CUSTOM CSS (GRADIENT + FONTS)
# -----------------------------
st.markdown("""
    <style>
    body {
        font-family: 'Segoe UI', sans-serif;
    }

    .main-title {
        font-size: 40px;
        font-weight: bold;
        background: -webkit-linear-gradient(left, #ff4b2b, #ff416c);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .subtitle {
        font-size: 18px;
        color: gray;
        margin-bottom: 20px;
    }

    .kpi-card {
        padding: 20px;
        border-radius: 15px;
        color: white;
        text-align: center;
        font-size: 18px;
        font-weight: bold;
        transition: 0.3s;
    }

    .kpi-card:hover {
        transform: scale(1.05);
    }

    .kpi1 { background: linear-gradient(45deg, #667eea, #764ba2); }
    .kpi2 { background: linear-gradient(45deg, #ff416c, #ff4b2b); }
    .kpi3 { background: linear-gradient(45deg, #00c6ff, #0072ff); }
    .kpi4 { background: linear-gradient(45deg, #11998e, #38ef7d); }

    </style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown('<div class="main-title">📊 Poll Results Visualizer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Transforming survey data into actionable insights</div>', unsafe_allow_html=True)

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("data/poll_data.csv")

# -----------------------------
# SIDEBAR (PROFESSIONAL)
# -----------------------------
st.sidebar.title("🔍 Filters")

region = st.sidebar.multiselect("Select Region", df["Region"].unique(), default=df["Region"].unique())
age = st.sidebar.multiselect("Select Age Group", df["Age_Group"].unique(), default=df["Age_Group"].unique())
gender = st.sidebar.multiselect("Select Gender", df["Gender"].unique(), default=df["Gender"].unique())

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Age_Group"].isin(age)) &
    (df["Gender"].isin(gender))
]

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f'<div class="kpi-card kpi1">Total Responses<br>{len(filtered_df)}</div>', unsafe_allow_html=True)

with col2:
    st.markdown(f'<div class="kpi-card kpi2">Unique Regions<br>{filtered_df["Region"].nunique()}</div>', unsafe_allow_html=True)

with col3:
    st.markdown(f'<div class="kpi-card kpi3">Questions Covered<br>{filtered_df["Question"].nunique()}</div>', unsafe_allow_html=True)

with col4:
    st.markdown(f'<div class="kpi-card kpi4">Avg Responses/Day<br>{round(len(filtered_df)/365, 2)}</div>', unsafe_allow_html=True)

# -----------------------------
# BAR CHART
# -----------------------------
st.subheader("📊 Answer Distribution")

question = st.selectbox("Select Question", filtered_df["Question"].unique())

q_df = filtered_df[filtered_df["Question"] == question]

bar_data = q_df["Answer"].value_counts().reset_index()
bar_data.columns = ["Answer", "Count"]

fig_bar = px.bar(
    bar_data,
    x="Answer",
    y="Count",
    color="Answer",
    title="Response Distribution"
)

st.plotly_chart(fig_bar, use_container_width=True)

# -----------------------------
# PIE CHART
# -----------------------------
st.subheader("🥧 Percentage Share")

fig_pie = px.pie(
    bar_data,
    names="Answer",
    values="Count",
    color_discrete_sequence=px.colors.sequential.RdBu
)

st.plotly_chart(fig_pie, use_container_width=True)

# -----------------------------
# REGION ANALYSIS
# -----------------------------
st.subheader("🌍 Region-wise Analysis")

region_data = filtered_df.groupby("Region").size().reset_index(name="Count")

fig_region = px.bar(
    region_data,
    x="Region",
    y="Count",
    color="Region",
    title="Responses by Region"
)

st.plotly_chart(fig_region, use_container_width=True)

# -----------------------------
# HEATMAP (ADVANCED FEATURE)
# -----------------------------
st.subheader("🔥 Region vs Answer Heatmap")

heatmap_data = pd.crosstab(filtered_df["Region"], filtered_df["Answer"])

fig_heatmap = px.imshow(heatmap_data, text_auto=True, color_continuous_scale="viridis")
st.plotly_chart(fig_heatmap, use_container_width=True)

# -----------------------------
# INSIGHTS SECTION
# -----------------------------
st.subheader("💡 Key Insights")

top_answer = bar_data.iloc[0]["Answer"]

st.success(f"🔥 Most popular answer for '{question}' is **{top_answer}**")
