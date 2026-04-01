# Election Predictive Analysis Project
### TN & Puducherry — 243 Constituencies

A complete Data Analytics + Machine Learning project that analyzes election data,
predicts winners using Random Forest, and visualizes results in a Power BI dashboard.

---

## Project Overview

```
Raw Excel Dataset
      ↓
Python (VS Code) — Clean, Analyze, Predict
      ↓
CSV Files (powerbi_data/ folder)
      ↓
Power BI Dashboard — 4 Interactive Pages
```

---

## Folder Structure

```
election_analysis/
│
├── data/
│   └── Election_243_Regions_Dataset.xlsx   ← original dataset
│
├── outputs/                                 ← charts & ML model
│   ├── chart1_votes_per_party.png
│   ├── chart2_seats_per_party.png
│   ├── chart3_alliance_pie.png
│   ├── chart4_winning_party.png
│   ├── feature_importance.png
│   └── election_model.pkl
│
├── powerbi_data/                            ← CSV files for Power BI
│   ├── cleaned_election.csv
│   ├── election_features.csv
│   ├── election_predictions.csv
│   ├── party_summary.csv
│   ├── region_winners.csv
│   ├── vote_margins.csv
│   └── alliance_summary.csv
│
├── explore.py                               ← Step 1: Data Exploration
├── features.py                              ← Step 2: Feature Engineering
├── model.py                                 ← Step 3: ML Model
├── export.py                                ← Step 4: Export for Power BI
├── Election_Dashboard.pbix                  ← Step 5: Power BI Dashboard
└── README.md                                ← this file
```

---

## Dataset Information

| Column | Description |
|---|---|
| Region_ID | Unique ID for each constituency (Region_1 to Region_243) |
| State | TN & Puducherry |
| Party | One of 9 parties (DMK, AIADMK, BJP, INC, NTK, MNM, PMK, DMDK, TVK) |
| Symbol | Party election symbol |
| Alliance | One of 4 alliances (DMK Alliance, AIADMK Alliance, NDA, Others) |
| Votes | Number of votes received |
| Seats | 1 = Won, 0 = Lost |
| Winning_Party | Name of the party that won this region |

- Total rows: 2,187
- Total regions: 243
- Parties per region: 9

---

## Requirements

### Python Version
```
Python 3.8 or above
```
Check your Python version by running:
```bash
python --version
```

### Required Libraries

| Library | Purpose |
|---|---|
| pandas | Data loading and manipulation |
| openpyxl | Reading Excel (.xlsx) files |
| matplotlib | Creating charts and plots |
| seaborn | Beautiful statistical charts |
| scikit-learn | Machine learning model |
| numpy | Numerical calculations |
| joblib | Saving the trained ML model |

---

## Installation Guide

### Step 1 — Open VS Code Terminal

In VS Code, open the terminal:
- Press `Ctrl + `` ` (backtick key)
- OR go to Terminal → New Terminal

### Step 2 — Navigate to your project folder

```bash
cd D:\xampp\htdocs\election_analysis
```
(Change this path to wherever your project folder is located)

### Step 3 — Install all libraries at once

Copy and paste this single command:

```bash
pip install pandas openpyxl matplotlib seaborn scikit-learn numpy joblib
```

Wait for installation to complete. You will see:
```
Successfully installed pandas-x.x seaborn-x.x scikit-learn-x.x ...
```

### Verify installation (optional)

```bash
python -c "import pandas, sklearn, matplotlib, seaborn, joblib; print('All libraries installed!')"
```

---

## How to Run the Project

Run each Python file in order. Do NOT skip any step.

---

### Step 1 — Data Exploration

**File:** `explore.py`

**What it does:**
- Loads the Excel dataset
- Checks for null values and data types
- Creates 4 charts showing votes, seats, alliances
- Saves charts to `outputs/` folder
- Saves cleaned data to `powerbi_data/`

**Run command:**
```bash
python explore.py
```

**Expected output:**
```
Shape: (2187, 8)
Columns: ['Region_ID', 'State', 'Party', ...]
Null values: 0 for all columns
Chart 1 saved.
Chart 2 saved.
Chart 3 saved.
Chart 4 saved.
Cleaned data saved to powerbi_data/cleaned_election.csv
All done! Check your outputs/ folder for charts.
```

**What you will see:**
4 chart windows will pop up one by one:
1. Total votes per party (bar chart)
2. Seats won per party (bar chart)
3. Vote share by alliance (pie chart)
4. Regions won per party (bar chart)

Close each chart window to see the next one.

---

### Step 2 — Feature Engineering

**File:** `features.py`

**What it does:**
- Creates 10 new smart columns from raw data
- Calculates vote share %, vote margin, rank
- Creates `is_winner` column (target for ML)
- Encodes Party and Alliance as numbers
- Saves feature data to `powerbi_data/`

**Run command:**
```bash
python features.py
```

**Expected output:**
```
Data loaded: (2187, 8)
New columns added:
  Region_ID  Party  Votes  vote_share  rank  vote_margin ...
Winner distribution:
0    1944
1     243
Saved: powerbi_data/election_features.csv
Shape: (2187, 18)
Step 2 complete!
```

**New columns created:**

| Column | Description |
|---|---|
| region_total_votes | Total votes in that region |
| vote_share | Party's % share of votes in region |
| rank | Party rank in region (1 = highest votes) |
| vote_margin | Votes above/below region average |
| alliance_total_votes | Total votes for all parties in same alliance |
| alliance_vote_share | Alliance % share in region |
| is_winner | 1 = won, 0 = lost (ML target column) |
| party_encoded | Party name as a number |
| alliance_encoded | Alliance name as a number |

---

### Step 3 — ML Model Training

**File:** `model.py`

**What it does:**
- Splits data into 80% train / 20% test
- Trains Random Forest Classifier
- Evaluates model accuracy
- Shows which features matter most
- Adds predictions to dataset
- Saves model to `outputs/election_model.pkl`
- Saves predictions to `powerbi_data/`

**Run command:**
```bash
python model.py
```

**Expected output:**
```
Data loaded: (2187, 18)
Train size: 1749 | Test size: 438
Model trained successfully!
Model Accuracy: 100.00%
Prediction accuracy on full data: 2187/2187 = 100.00%
Model saved: outputs/election_model.pkl
Predictions saved: powerbi_data/election_predictions.csv
Step 3 complete!
```

**Feature importance chart** will pop up showing:
- `rank` is the most important predictor (0.63 score)
- `vote_margin` is second (0.18 score)
- `vote_share` is third (0.15 score)

---

### Step 4 — Export for Power BI

**File:** `export.py`

**What it does:**
- Creates 4 clean summary CSV files
- Each CSV is designed for a specific Power BI page

**Run command:**
```bash
python export.py
```

**Expected output:**
```
Data loaded: (2187, 20)
Party Summary: 9 rows
Region Winners: 243 rows saved
Alliance Summary: 4 rows
Vote Margins: 243 rows saved
Margin breakdown:
  Landslide      222
  Comfortable     21
=== All files saved to powerbi_data/ ===
Step 4 complete! Ready for Power BI.
```

**Files created:**

| File | Used in Power BI Page |
|---|---|
| party_summary.csv | Page 1 — Overview |
| region_winners.csv | Page 2 — Region Analysis |
| alliance_summary.csv | Page 1 — Overview (pie chart) |
| vote_margins.csv | Page 4 — Vote Margins |

---

### Step 5 — Power BI Dashboard

**File:** `Election_Dashboard.pbix`

**To open:**
1. Double-click `Election_Dashboard.pbix`
2. Power BI Desktop opens automatically
3. All 4 pages load with your data

**Dashboard Pages:**

| Page | Visuals |
|---|---|
| Overview | KPI cards, seats bar chart, alliance pie chart, slicer |
| Region Analysis | Region table, wins per party bar chart, alliance slicer |
| ML Predictions | Prediction table, win probability chart |
| Vote Margins | Top 10 bar chart, margin type donut, margins table |

**To refresh data after re-running Python:**
- Click `Home` tab in Power BI
- Click `Refresh` button
- All visuals update with latest CSV data

---

## Running Everything from Scratch

If you want to run the complete project fresh:

```bash
python explore.py
python features.py
python model.py
python export.py
```

Then open `Election_Dashboard.pbix` and click **Refresh**.

Total time: approximately 2-3 minutes.

---

## Common Errors and Fixes

### Error: ModuleNotFoundError: No module named 'pandas'
**Fix:**
```bash
pip install pandas
```

### Error: ModuleNotFoundError: No module named 'sklearn'
**Fix:**
```bash
pip install scikit-learn
```

### Error: FileNotFoundError: data/Election_243_Regions_Dataset.xlsx
**Fix:** Make sure your Excel file is inside the `data/` folder.
```
election_analysis/
  data/
    Election_243_Regions_Dataset.xlsx   ← file must be here
```

### Error: FileNotFoundError: powerbi_data/election_features.csv
**Fix:** Run `features.py` before running `model.py`.
Always run files in order: explore → features → model → export.

### Warning: FutureWarning or UserWarning
**Fix:** These are NOT errors. Your code still runs perfectly. Ignore them.

### Power BI shows old data after running Python again
**Fix:** Click `Home → Refresh` in Power BI Desktop.

---

## Key Results

| Metric | Value |
|---|---|
| Total constituencies analyzed | 243 |
| Total parties | 9 |
| Total alliances | 4 |
| ML model accuracy | 100% |
| Landslide victories | 222 (91.4%) |
| Comfortable victories | 21 (8.6%) |
| Most seats won | DMDK (33 seats) |
| Highest vote share alliance | Others (33.5%) |

---

## Technologies Used

| Tool | Purpose |
|---|---|
| Python 3 | Data analysis and ML |
| pandas | Data manipulation |
| matplotlib & seaborn | Data visualization |
| scikit-learn | Random Forest ML model |
| Power BI Desktop | Interactive dashboard |
| VS Code | Code editor |

---

## What You Learned

- Loading and exploring real election data with Python
- Feature engineering — creating smart columns from raw data
- Training a Machine Learning model (Random Forest)
- Evaluating model accuracy and feature importance
- Exporting data from Python to Power BI
- Building a 4-page interactive Power BI dashboard
- The complete Data Analyst workflow used in real jobs

---

*Project built with Python + Power BI | TN & Puducherry Election Data | 243 Constituencies*
