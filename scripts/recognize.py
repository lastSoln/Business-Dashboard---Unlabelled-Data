import pandas as pd
import re

from sentence_transformers import SentenceTransformer
from sklearn.cluster import KMeans

# -------------------------
# LOAD DATA
# -------------------------

df = pd.read_csv("customer_support_tickets.csv")

# -------------------------
# CREATE TEXT COLUMN
# -------------------------

df["text"] = (
    df["Ticket Description"].fillna("")
)

# -------------------------
# CLEAN TEXT
# -------------------------

def clean_text(text):

    text = str(text).lower()

    text = re.sub(r"http\S+", "", text)

    text = re.sub(
        r"\S+@\S+",
        "",
        text
    )

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        "",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()

df["clean_text"] = (
    df["text"]
    .astype(str)
    .apply(clean_text)
)

# -------------------------
# REMOVE EMPTY RECORDS
# -------------------------

df = df[
    df["clean_text"].str.len() > 5
]

# -------------------------
# REMOVE DUPLICATES
# -------------------------

df = df.drop_duplicates(
    subset=["clean_text"]
)

# -------------------------
# EMBEDDINGS
# -------------------------

print("Loading model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

print("Generating embeddings...")

embeddings = model.encode(
    df["clean_text"].tolist(),
    show_progress_bar=True
)

# -------------------------
# CLUSTERING
# -------------------------

NUM_CLUSTERS = 6

print("Creating clusters...")

kmeans = KMeans(
    n_clusters=NUM_CLUSTERS,
    random_state=42,
    n_init=10
)

df["cluster"] = kmeans.fit_predict(
    embeddings
)

# -------------------------
# SHOW CLUSTERS
# -------------------------

for cluster in sorted(df["cluster"].unique()):

    print("\n")
    print("=" * 60)
    print(f"CLUSTER {cluster}")
    print("=" * 60)

    samples = df[
        df["cluster"] == cluster
    ]["clean_text"].head(10)

    for sample in samples:
        print(sample)

# -------------------------
# SAVE RESULTS
# -------------------------

df.to_csv(
    "clustered_tickets.csv",
    index=False
)

print("\nSaved to clustered_tickets.csv")