import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report
import joblib
import os

# ── Load feature data ──────────────────────────────────────────
df = pd.read_csv("powerbi_data/election_features.csv")
print("Data loaded:", df.shape)

# ── Define features (X) and target (y) ────────────────────────
features = [
    "vote_share",
    "rank",
    "vote_margin",
    "alliance_vote_share",
    "party_encoded",
    "alliance_encoded",
    "region_total_votes"
]

X = df[features]
y = df["is_winner"]

print("\nFeatures used:", features)
print("Target — is_winner distribution:")
print(y.value_counts())

# ── Split into train and test sets (80/20) ────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"\nTrain size: {len(X_train)} | Test size: {len(X_test)}")

# ── Train Random Forest model ──────────────────────────────────
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print("\nModel trained successfully!")

# ── Evaluate the model ────────────────────────────────────────
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# ── Chart: Feature importance ─────────────────────────────────
os.makedirs("outputs", exist_ok=True)
importance = pd.Series(model.feature_importances_, index=features)
importance = importance.sort_values(ascending=False)

plt.figure(figsize=(10, 5))
importance.plot(kind="bar", color="steelblue")
plt.title("Feature Importance — What Predicts Election Winners")
plt.ylabel("Importance Score")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("outputs/feature_importance.png")
plt.show()
print("Feature importance chart saved.")

# ── Add predictions back to full dataset ─────────────────────
df["predicted_winner"] = model.predict(X)
df["win_probability"]  = model.predict_proba(X)[:, 1].round(4)

# ── Check prediction accuracy per region ─────────────────────
correct = (df["predicted_winner"] == df["is_winner"]).sum()
total   = len(df)
print(f"\nPrediction accuracy on full data: {correct}/{total} = {correct/total*100:.2f}%")

# ── Show sample predictions ───────────────────────────────────
print("\nSample predictions:")
print(df[["Region_ID", "Party", "vote_share", "is_winner",
          "predicted_winner", "win_probability"]].head(9).to_string())

# ── Save model and predictions ────────────────────────────────
joblib.dump(model, "outputs/election_model.pkl")
print("\nModel saved: outputs/election_model.pkl")

df.to_csv("powerbi_data/election_predictions.csv", index=False)
print("Predictions saved: powerbi_data/election_predictions.csv")
print("\nStep 3 complete!")