import pandas as pd
import json
from groq import Groq
import os
from dotenv import load_dotenv
# ----------------------------
# CONFIG
# ----------------------------


load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ----------------------------
# LOAD CLUSTERED DATA
# ----------------------------

df = pd.read_csv("clustered_tickets.csv")

# ----------------------------
# STORE RESULTS
# ----------------------------

cluster_info = {}

# ----------------------------
# LOOP THROUGH CLUSTERS
# ----------------------------

for cluster_id in sorted(df["cluster"].unique()):

    print(f"\nProcessing Cluster {cluster_id}")

    examples = (
        df[df["cluster"] == cluster_id]
        ["clean_text"]
        .dropna()
        .head(15)
        .tolist()
    )

    examples_text = "\n".join(examples)

    prompt = f"""
You are a customer support analyst.

Below are customer support tickets that belong
to the same issue category.

TICKETS:

{examples_text}

Analyze them and return ONLY valid JSON.

Example:

{{
    "category": "Refund Issues",
    "description": "Customers reporting delays or problems receiving refunds.",
    "recommendation": "Review refund workflows and reduce processing delays."
}}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    result = (
        response.choices[0]
        .message
        .content
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    try:

        data = json.loads(result)

        cluster_info[cluster_id] = data

        print(
            f"✓ {data['category']}"
        )

    except Exception as e:

        print(
            f"Failed Cluster {cluster_id}"
        )

        print(result)

# ----------------------------
# SAVE RESULTS
# ----------------------------

mapping_rows = []

for cluster_id, info in cluster_info.items():

    mapping_rows.append(
        {
            "cluster": cluster_id,
            "category": info["category"],
            "description": info["description"],
            "recommendation": info["recommendation"]
        }
    )

mapping_df = pd.DataFrame(
    mapping_rows
)

mapping_df.to_csv(
    "cluster_categories.csv",
    index=False
)

# ----------------------------
# MAP TO ORIGINAL DATA
# ----------------------------

cluster_map = {
    cluster: info["category"]
    for cluster, info in cluster_info.items()
}

df["issue_category"] = (
    df["cluster"]
    .map(cluster_map)
)

df.to_csv(
    "final_ticket_categories.csv",
    index=False
)

print(
    "\nSaved:"
)

print(
    "cluster_categories.csv"
)

print(
    "final_ticket_categories.csv"
)