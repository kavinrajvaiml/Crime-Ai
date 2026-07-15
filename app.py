import streamlit as st
import pandas as pd
import plotly.express as px

# ===========================
# PAGE CONFIG
# ===========================
st.set_page_config(
    page_title="CrimeLink AI",
    page_icon="🚔",
    layout="wide"
)

st.title("🚔 CrimeLink AI")
st.subheader("AI-Powered Crime Analytics Dashboard")

st.info("""
CrimeLink AI is an interactive dashboard that analyzes crime data from 2001–2012.
Users can filter by state, year, crime type, and district to explore crime trends
and support data-driven policing decisions.
""")

# ===========================
# LOAD DATA
# ===========================
df = pd.read_csv("01_District_wise_crimes_committed_IPC_2001_2012.csv")

# Remove unwanted rows
df = df[df["DISTRICT"] != "TOTAL"]
df = df[df["DISTRICT"] != "DELHI UT TOTAL"]

# ===========================
# METRICS
# ===========================
col1, col2, col3 = st.columns(3)

col1.metric("📄 Total Records", len(df))
col2.metric("🏛 States", df["STATE/UT"].nunique())
col3.metric("📍 Districts", df["DISTRICT"].nunique())

st.divider()

# ===========================
# FILTERS
# ===========================
# ===========================
# SIDEBAR FILTERS
# ===========================

st.sidebar.title("🔎 Filters")

state = st.sidebar.selectbox(
    "Select State",
    ["All"] + sorted(df["STATE/UT"].unique())
)

if state == "All":
    filtered_df = df.copy()
else:
    filtered_df = df[df["STATE/UT"] == state]

year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(filtered_df["YEAR"].unique())
)

if year != "All":
    filtered_df = filtered_df[filtered_df["YEAR"] == year]

crime_type = st.sidebar.selectbox(
    "Select Crime Type",
    [
        "MURDER",
        "ATTEMPT TO MURDER",
        "RAPE",
        "KIDNAPPING & ABDUCTION",
        "ROBBERY",
        "BURGLARY",
        "RIOTS",
        "ARSON"
    ]
)

districts = sorted(filtered_df["DISTRICT"].unique())

district = st.sidebar.selectbox(
    "Search District",
    ["All"] + districts
)

if district != "All":
    district_df = filtered_df[filtered_df["DISTRICT"] == district]
else:
    district_df = filtered_df

# 👇 ADD THE DISTRICT SEARCH HERE

# ===========================
# District Search
# ===========================

districts = sorted(filtered_df["DISTRICT"].unique())

district = st.selectbox(
    "🔍 Search District",
    ["All"] + districts
)

if district != "All":
    district_df = filtered_df[filtered_df["DISTRICT"] == district]
else:
    district_df = filtered_df

# ===========================
# Dataset Preview
# ===========================


# ===========================
# Top 10 Districts Chart
# ===========================


st.subheader("📋 Dataset Preview")
st.dataframe(district_df.head())

st.download_button(
    label="📥 Download Filtered Dataset",
    data=district_df.to_csv(index=False),
    file_name="filtered_crime_data.csv",
    mime="text/csv"
)

# ===========================
# TOP 10 DISTRICTS
# ===========================
st.subheader(f"🏆 Top 10 Districts - {crime_type}")

top_district = (
    district_df.groupby("DISTRICT")[crime_type]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig1 = px.bar(
    x=top_district.index,
    y=top_district.values,
    labels={"x":"District","y":crime_type},
    title=f"Top 10 Districts by {crime_type}"
)

st.plotly_chart(fig1, width="stretch", key="district_chart")

# ===========================
# YEAR TREND
# ===========================
st.subheader(f"📈 {crime_type} Trend")

year_data = (
    district_df.groupby("YEAR")[crime_type]
    .sum()
    .reset_index()
)

fig2 = px.line(
    year_data,
    x="YEAR",
    y=crime_type,
    markers=True,
    title=f"{crime_type} Over Years"
)

st.plotly_chart(fig2, width="stretch", key="year_chart")

# ===========================
# TOP STATES
# ===========================
st.subheader("🏛 Top 10 States")

top_states = (
    district_df.groupby("STATE/UT")[crime_type]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig3 = px.bar(
    x=top_states.index,
    y=top_states.values,
    labels={"x":"State","y":crime_type},
    title=f"Top States by {crime_type}"
)

st.plotly_chart(fig3, width="stretch", key="state_chart")

# ===========================
# PIE CHART
# ===========================
st.subheader("🥧 Crime Distribution")

fig4 = px.pie(
    values=top_states.values,
    names=top_states.index,
    title=f"{crime_type} Distribution"
)

st.plotly_chart(fig4, width="stretch", key="pie_chart")

# ===========================
# AI INSIGHTS
# ===========================
st.subheader("🤖 AI Crime Insights")

highest = top_district.idxmax()
highest_value = int(top_district.max())

lowest = top_district.idxmin()
lowest_value = int(top_district.min())

average = int(top_district.mean())

st.success(f"""
### 📊 Crime Analysis

🔴 Highest {crime_type}: **{highest}** ({highest_value})

🟢 Lowest {crime_type}: **{lowest}** ({lowest_value})

📈 Average Cases: **{average}**
""")

st.warning(f"""
### 🚓 AI Recommendation

• Increase police patrols in **{highest}**.

• Improve CCTV surveillance in high-crime districts.

• Focus on crime prevention during peak years.

• Allocate resources based on yearly crime trends.
""")



st.divider()

st.markdown("""
---
### 🚔 CrimeLink AI Dashboard



Built using:
- 🐍 Python
- 📊 Streamlit
- 🐼 Pandas
- 📈 Plotly

Crime Dataset: **2001–2012**
""")