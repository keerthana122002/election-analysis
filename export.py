import pandas as pd
import os

# ── Load predictions ───────────────────────────────────────────
df = pd.read_csv("powerbi_data/election_predictions.csv")
print("Data loaded:", df.shape)
os.makedirs("powerbi_data", exist_ok=True)

# ── Export 1: Party summary ────────────────────────────────────
party_summary = df.groupby("Party").agg(
    total_votes    = ("Votes", "sum"),
    seats_won      = ("Seats", "sum"),
    regions_fought = ("Region_ID", "count"),
    avg_vote_share = ("vote_share", "mean"),
    avg_win_prob   = ("win_probability", "mean")
).reset_index()
party_summary["win_rate_%"] = (
    party_summary["seats_won"] / party_summary["regions_fought"] * 100
).round(2)
party_summary["avg_vote_share"] = party_summary["avg_vote_share"].round(2)
party_summary["avg_win_prob"]   = party_summary["avg_win_prob"].round(4)
party_summary.to_csv("powerbi_data/party_summary.csv", index=False)
print("\nParty Summary:")
print(party_summary.to_string())

# ── Export 2: Region winners ───────────────────────────────────
region_winners = df[df["is_winner"] == 1][[
    "Region_ID", "Party", "Alliance", "Votes",
    "vote_share", "vote_margin", "win_probability", "predicted_winner"
]].copy()
region_winners["prediction_correct"] = (
    region_winners["predicted_winner"] == 1
).astype(int)
region_winners.to_csv("powerbi_data/region_winners.csv", index=False)
print(f"\nRegion Winners: {len(region_winners)} rows saved")

# ── Export 3: Alliance summary ────────────────────────────────
alliance_summary = df.groupby("Alliance").agg(
    total_votes    = ("Votes", "sum"),
    seats_won      = ("Seats", "sum"),
    regions_fought = ("Region_ID", "count"),
    avg_vote_share = ("alliance_vote_share", "mean")
).reset_index()
alliance_summary["vote_share_%"] = (
    alliance_summary["total_votes"] /
    alliance_summary["total_votes"].sum() * 100
).round(2)
alliance_summary["avg_vote_share"] = alliance_summary["avg_vote_share"].round(2)
alliance_summary.to_csv("powerbi_data/alliance_summary.csv", index=False)
print("\nAlliance Summary:")
print(alliance_summary.to_string())

# ── Export 4: Vote margins ────────────────────────────────────
margins = df[df["is_winner"] == 1][[
    "Region_ID", "Party", "Alliance",
    "Votes", "vote_share", "vote_margin"
]].copy()
margins["margin_type"] = margins["vote_margin"].apply(
    lambda x: "Landslide" if x > 20000 else ("Comfortable" if x > 5000 else "Close Race")
)
margins = margins.sort_values("vote_margin", ascending=False)
margins.to_csv("powerbi_data/vote_margins.csv", index=False)
print(f"\nVote Margins: {len(margins)} rows saved")
print("\nMargin breakdown:")
print(margins["margin_type"].value_counts())

# ── Final summary ─────────────────────────────────────────────
print("\n=== All files saved to powerbi_data/ ===")
for f in os.listdir("powerbi_data"):
    size = os.path.getsize(f"powerbi_data/{f}")
    print(f"  {f}  ({size:,} bytes)")

print("\nStep 4 complete! Ready for Power BI.")