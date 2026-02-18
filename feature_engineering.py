import pandas as pd
import numpy as np

# Load cleaned data
df = pd.read_csv("data/cleaned_stock_data.csv")

print("Initial Data:")
print(df.head())

# -----------------------------
# 1. Handle Missing Values
# -----------------------------

df = df.fillna(df.median(numeric_only=True))

# -----------------------------
# 2. Create Analytical Features
# -----------------------------

# Profitability Score (based on ROE)
df["Profitability_Score"] = np.where(df["ROE"] > 0.15, "High",
                              np.where(df["ROE"] > 0.08, "Medium", "Low"))

# Debt Risk Category
df["Debt_Risk"] = np.where(df["Debt_to_Equity"] < 0.5, "Low",
                    np.where(df["Debt_to_Equity"] < 1.5, "Moderate", "High"))

# Valuation Category
df["Valuation"] = np.where(df["PE_Ratio"] < 20, "Undervalued",
                    np.where(df["PE_Ratio"] < 35, "Fairly Valued", "Overvalued"))

# Growth Category
df["Growth_Category"] = np.where(df["Revenue_Growth"] > 0.15, "High Growth",
                          np.where(df["Revenue_Growth"] > 0.05, "Moderate Growth", "Low Growth"))

# -----------------------------
# Save Enhanced Dataset
# -----------------------------

df.to_csv("data/engineered_stock_data.csv", index=False)

print("\nFeature engineering completed and saved.")

print("\nSummary Statistics:")
print(df.describe())