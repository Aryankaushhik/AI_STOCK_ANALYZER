# ===============================
# DAY 4 – Stock Scoring Model
# ===============================

import pandas as pd
from sklearn.preprocessing import MinMaxScaler

# Load dataset
df = pd.read_csv("data/stock_fundamental_data.csv")

# Select scoring columns
scoring_columns = ["ROE", "Revenue_Growth", "PE_Ratio", "Debt_to_Equity"]
print(df.columns)

# Remove rows with missing values
df = df.dropna(subset=scoring_columns)

# Initialize scaler
scaler = MinMaxScaler()

# Normalize metrics
df[scoring_columns] = scaler.fit_transform(df[scoring_columns])

# Invert metrics where lower is better
df["PE_Ratio"] = 1 - df["PE_Ratio"]
df["Debt_to_Equity"] = 1 - df["Debt_to_Equity"]

# Create composite score
df["Stock_Score"] = (
    df["ROE"] * 0.35 +
    df["Revenue_Growth"] * 0.30 +
    df["PE_Ratio"] * 0.20 +
    df["Debt_to_Equity"] * 0.15
)

# Rank stocks
df["Rank"] = df["Stock_Score"].rank(ascending=False)

# Sort by best stocks
df = df.sort_values(by="Stock_Score", ascending=False)

print("\nTop 10 Stocks Based on Score:\n")
print(df[["Stock", "Stock_Score", "Rank"]].head(10))

# Save ranked results
df.to_csv("data/ranked_stocks.csv", index=False)

print("\nScoring Model Completed Successfully.")
