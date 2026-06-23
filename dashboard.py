import streamlit as st
import pandas as pd

# ------------------------
# PAGE CONFIG
# ------------------------

st.set_page_config(
    page_title="Customer Support Intelligence Dashboard",
    page_icon="🎫",
    layout="wide"
)

# ------------------------
# LOAD DATA
# ------------------------

df = pd.read_csv(
    "data/final_ticket_categories.csv"
)

# ------------------------
# KPIs
# ------------------------

total_tickets = len(df)

issue_categories = (
    df["issue_category"]
    .nunique()
)

top_issue = (
    df["issue_category"]
    .value_counts()
    .idxmax()
)

avg_rating = (
    df["Customer Satisfaction Rating"]
    .mean()
)

top_count = (
    df["issue_category"]
    .value_counts()
    .max()
)

top_percentage = (
    top_count / total_tickets
) * 100

# ------------------------
# HEADER
# ------------------------

st.title(
    "🎫 AI Customer Support Intelligence Dashboard"
)

st.markdown("""
### TechEase Solutions

TechEase Solutions is a global consumer electronics company specializing in laptops,
smartphones, smart home devices, and productivity software.

The company serves customers across multiple regions through online and retail channels,
providing technical support via email, phone, and live chat services.

As customer volumes increased, management sought a better understanding of the most
common support issues, customer satisfaction levels, and operational improvement opportunities.
""")

st.divider()

# ------------------------
# BUSINESS QUESTION
# ------------------------

st.subheader(
    "🎯 Business Objective"
)

st.success("""
How can TechEase Solutions reduce customer complaints,
improve customer satisfaction, and optimize support operations
based on customer support ticket data?
""")


# ------------------------
# COMPANY SNAPSHOT
# ------------------------

st.subheader(
    "🏢 Company Snapshot"
)

col1, col2, col3 = st.columns(3)

with col1:
    st.info("""
**Industry**

Consumer Electronics
""")

with col2:
    st.info("""
**Support Channels**

Email, Phone, Live Chat
""")

with col3:
    st.info("""
**Issue Categories Identified**

6
""")

# ------------------------
# KPI SECTION
# ------------------------

st.subheader(
    "📊 Support Operations Overview"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🎫 Total Tickets",
    f"{total_tickets:,}"
)

col2.metric(
    "📂 Issue Categories",
    issue_categories
)

top_issue_short = (
    top_issue
    .replace(" Issues", "")
    .replace(" & Security", "")
)

col3.metric(
    "🔥 Top Issue",
    top_issue_short
)

avg_rating = (
    df["Customer Satisfaction Rating"]
    .mean()
)

if avg_rating >= 4:
    satisfaction_label = "High"
elif avg_rating >= 3:
    satisfaction_label = "Moderate"
else:
    satisfaction_label = "Low"

col4.metric(
    "⭐ Satisfaction",
    satisfaction_label
)

# ------------------------
# CRITICAL FINDING
# ------------------------

st.subheader(
    "🚨 Critical Finding"
)

st.error(
    f"""
**{top_issue}** represents approximately **{top_percentage:.1f}%**
of all customer support tickets.

This category is the single largest contributor to support workload
and customer frustration. Reducing issues in this area could significantly
improve customer experience while lowering operational support costs.
"""
)

# ------------------------
# EXECUTIVE SUMMARY
# ------------------------

st.subheader(
    "📋 Executive Summary"
)

st.markdown(f"""
- A total of **{total_tickets:,} support tickets** were analyzed.

- AI-driven semantic classification identified **{issue_categories} major customer issue categories**.

- **{top_issue}** emerged as the most common customer complaint, accounting for approximately **{top_percentage:.1f}%** of all tickets.

- Customer satisfaction and ticket trends across issue categories will be explored in subsequent sections of this dashboard.

- The findings provide management with actionable insights to prioritize operational improvements and enhance customer experience.
""")