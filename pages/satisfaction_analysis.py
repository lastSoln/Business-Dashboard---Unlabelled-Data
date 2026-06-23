import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Satisfaction Analysis",
    page_icon="⭐",
    layout="wide"
)

df = pd.read_csv(
    "data/final_ticket_categories.csv"
)

st.title("⭐ Customer Satisfaction Analysis")

st.markdown("""
This section evaluates customer satisfaction across
different issue categories.
""")

# -----------------------
# SATISFACTION BY ISSUE
# -----------------------

satisfaction = (
    df.groupby(
        "issue_category"
    )["Customer Satisfaction Rating"]
    .mean()
    .reset_index()
)

satisfaction.columns = [
    "Issue Category",
    "Average Satisfaction"
]

fig = px.bar(
    satisfaction,
    x="Issue Category",
    y="Average Satisfaction",
    title="Average Satisfaction by Issue Category"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# RATINGS DISTRIBUTION
# -----------------------

ratings = (
    df["Customer Satisfaction Rating"]
    .value_counts()
    .sort_index()
    .reset_index()
)

ratings.columns = [
    "Rating",
    "Count"
]

fig = px.bar(
    ratings,
    x="Rating",
    y="Count",
    title="Customer Satisfaction Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# -----------------------
# INSIGHT
# -----------------------

worst_category = (
    satisfaction
    .sort_values(
        by="Average Satisfaction"
    )
    .iloc[0]["Issue Category"]
)

st.warning(
    f"""
Customers experiencing **{worst_category}**
report the lowest satisfaction levels.

Improving support quality and resolution speed
for this issue category could have the greatest
impact on customer experience.
"""
)