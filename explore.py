import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ── Load your dataset ──────────────────────────────────────────
df = pd.read_excel("data/Election_243_Regions_Dataset.xlsx")

print("Shape:", df.shape)
print("\nColumns:", list(df.columns))
print("\nFirst 5 rows:")
print(df.head())
print("\nNull values:")
print(df.isnull().sum())

# ── Create output folder ───────────────────────────────────────
os.makedirs("outputs", exist_ok=True)
os.makedirs("powerbi_data", exist_ok=True)

# ── Chart 1: Total votes per party ────────────────────────────
party_votes = df.groupby("Party")["Votes"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(x=party_votes.index, y=party_votes.values, palette="Blues_d")
plt.title("Total Votes per Party — TN & Puducherry")
plt.xlabel("Party")
plt.ylabel("Total Votes")
plt.tight_layout()
plt.savefig("outputs/chart1_votes_per_party.png")
plt.show()
print("Chart 1 saved.")

# ── Chart 2: Seats won per party ──────────────────────────────
seats = df.groupby("Party")["Seats"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 5))
sns.barplot(x=seats.index, y=seats.values, palette="Greens_d")
plt.title("Seats Won per Party")
plt.xlabel("Party")
plt.ylabel("Seats Won")
plt.tight_layout()
plt.savefig("outputs/chart2_seats_per_party.png")
plt.show()
print("Chart 2 saved.")

# ── Chart 3: Alliance vote share ──────────────────────────────
alliance_votes = df.groupby("Alliance")["Votes"].sum()

plt.figure(figsize=(7, 7))
plt.pie(alliance_votes.values, labels=alliance_votes.index, autopct="%1.1f%%", startangle=140)
plt.title("Vote Share by Alliance")
plt.tight_layout()
plt.savefig("outputs/chart3_alliance_pie.png")
plt.show()
print("Chart 3 saved.")

# ── Chart 4: Winning party frequency ──────────────────────────
win_freq = df["Winning_Party"].value_counts()

plt.figure(figsize=(10, 5))
sns.barplot(x=win_freq.index, y=win_freq.values, palette="Oranges_d")
plt.title("How Many Regions Each Party Won")
plt.xlabel("Party")
plt.ylabel("Regions Won")
plt.tight_layout()
plt.savefig("outputs/chart4_winning_party.png")
plt.show()
print("Chart 4 saved.")

# ── Save cleaned data ──────────────────────────────────────────
df.to_csv("powerbi_data/cleaned_election.csv", index=False)
print("\nCleaned data saved to powerbi_data/cleaned_election.csv")
print("\nAll done! Check your outputs/ folder for charts.")