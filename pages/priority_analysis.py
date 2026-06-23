import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Priority Analysis",
    page_icon="🔥",
    layout="wide"
)

df = pd.read_csv(
    "data/final_ticket_categories.csv"
)

st.title("🔥 Support Priority Analysis")

st.markdown("""
This section identifies which issue categories
generate the most urgent support requests.
""")

# -----------------------
# PRIORITY BREAKDOWN
# -----------------------

priority_data = pd.crosstab(
    df["issue_category"],
    df["Ticket Priority"]
)

priority_data = (
    priority_data
    .reset_index()
)

priority_long = priority_data.melt(
    id_vars="issue_category",
    var_name="Priority",
    value_name="Count"
)

fig = px.bar(
    priority_long,
    x="issue_category",
    y="Count",
    color="Priority",
    barmode="stack",
    title="Priority Distribution by Issue Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# HIGH PRIORITY ISSUES
# -----------------------

high_priority = (
    df[
        df["Ticket Priority"] == "High"
    ]
)

high_counts = (
    high_priority["issue_category"]
    .value_counts()
    .reset_index()
)

high_counts.columns = [
    "Issue Category",
    "High Priority Tickets"
]

fig = px.bar(
    high_counts,
    x="Issue Category",
    y="High Priority Tickets",
    title="High Priority Tickets by Issue Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

top_high = (
    high_counts.iloc[0]["Issue Category"]
)

st.error(
    f"""
🚨 Operational Risk

{top_high} generates the highest volume of
urgent support requests.

This category should be prioritized to reduce
ticket escalations and improve response efficiency.
"""
)