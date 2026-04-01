import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder
import os

# ── Load cleaned data ──────────────────────────────────────────
df = pd.read_excel("data/Election_243_Regions_Dataset.xlsx")
print("Data loaded:", df.shape)

# ── Feature 1: Total votes per region ─────────────────────────
df["region_total_votes"] = df.groupby("Region_ID")["Votes"].transform("sum")

# ── Feature 2: Vote share % per party in each region ──────────
df["vote_share"] = (df["Votes"] / df["region_total_votes"] * 100).round(2)

# ── Feature 3: Rank of each party within region (1 = winner) ──
df["rank"] = df.groupby("Region_ID")["Votes"].rank(ascending=False, method="min").astype(int)

# ── Feature 4: Vote margin (votes - region average) ───────────
df["region_avg_votes"] = df.groupby("Region_ID")["Votes"].transform("mean")
df["vote_margin"] = (df["Votes"] - df["region_avg_votes"]).round(0)

# ── Feature 5: Alliance total votes per region ────────────────
df["alliance_total_votes"] = df.groupby(
    ["Region_ID", "Alliance"])["Votes"].transform("sum")

# ── Feature 6: Alliance vote share % per region ───────────────
df["alliance_vote_share"] = (
    df["alliance_total_votes"] / df["region_total_votes"] * 100).round(2)

# ── Feature 7: is_winner — TARGET COLUMN (1 = won, 0 = lost) ──
df["is_winner"] = df["Seats"].apply(lambda x: 1 if x == 1 else 0)

# ── Feature 8: Encode Party and Alliance as numbers ───────────
le_party    = LabelEncoder()
le_alliance = LabelEncoder()
df["party_encoded"]    = le_party.fit_transform(df["Party"])
df["alliance_encoded"] = le_alliance.fit_transform(df["Alliance"])

# ── Print summary ──────────────────────────────────────────────
print("\nNew columns added:")
print(df[["Region_ID", "Party", "Votes", "vote_share",
          "rank", "vote_margin", "alliance_vote_share",
          "is_winner", "party_encoded"]].head(9))

print("\nWinner distribution:")
print(df["is_winner"].value_counts())

print("\nTop vote share per region (winners only):")
winners = df[df["is_winner"] == 1][["Region_ID", "Party", "vote_share", "rank"]]
print(winners.head(10))

# ── Save feature file ──────────────────────────────────────────
os.makedirs("powerbi_data", exist_ok=True)
df.to_csv("powerbi_data/election_features.csv", index=False)
print("\nSaved: powerbi_data/election_features.csv")
print("Shape:", df.shape)
print("\nStep 2 complete!")