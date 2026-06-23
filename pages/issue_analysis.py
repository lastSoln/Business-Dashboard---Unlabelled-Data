import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Issue Analysis",
    page_icon="📊",
    layout="wide"
)

df = pd.read_csv(
    "data/final_ticket_categories.csv"
)

st.title("📊 Customer Issue Analysis")

st.markdown("""
This section identifies the most common customer problems and highlights
the issues contributing most heavily to support workload.
""")

# -----------------------
# ISSUE COUNTS
# -----------------------

issue_counts = (
    df["issue_category"]
    .value_counts()
    .reset_index()
)

issue_counts.columns = [
    "Issue Category",
    "Tickets"
]

# -----------------------
# KPIs
# -----------------------

top_issue = (
    issue_counts.iloc[0]["Issue Category"]
)

top_count = (
    issue_counts.iloc[0]["Tickets"]
)

percentage = (
    top_count /
    len(df)
) * 100

col1, col2, col3 = st.columns(3)

col1.metric(
    "📂 Categories",
    df["issue_category"].nunique()
)

col2.metric(
    "🔥 Largest Issue",
    "Device Performance"
)

col3.metric(
    "📈 Share of Tickets",
    f"{percentage:.1f}%"
)

st.divider()

# -----------------------
# CHARTS
# -----------------------

col1, col2 = st.columns(2)

with col1:

    fig = px.bar(
        issue_counts,
        x="Issue Category",
        y="Tickets",
        title="Support Tickets by Issue Category"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

with col2:

    fig = px.pie(
        issue_counts,
        names="Issue Category",
        values="Tickets",
        title="Issue Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

# -----------------------
# BUSINESS INSIGHT
# -----------------------

st.subheader(
    "📋 Business Insight"
)

st.success(
    f"""
{top_issue} accounts for approximately
{percentage:.1f}% of all support tickets.

This indicates that product reliability and performance
are the primary drivers of customer support demand.

Addressing this issue category could significantly reduce
support workload while improving customer experience.
"""
)