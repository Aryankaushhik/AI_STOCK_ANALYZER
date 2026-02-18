# ===============================
# DAY 3 – Exploratory Data Analysis
# ===============================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/stock_fundamental_data.csv")

print("Dataset Loaded Successfully\n")
print("First 5 Rows:")
print(df.head())

# ======================================
# 1️⃣ Summary Statistics
# ======================================
print("\nSummary Statistics:")
print(df.describe())

# ======================================
# 2️⃣ Correlation Heatmap
# ======================================
plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()

# ======================================
# 3️⃣ Distribution Plots
# ======================================

numeric_columns = ["PE_ratio", "ROE", "Debt_to_Equity", "Revenue_Growth"]

for col in numeric_columns:
    if col in df.columns:
        plt.figure()
        df[col].hist(bins=20)
        plt.title(f"{col} Distribution")
        plt.xlabel(col)
        plt.ylabel("Frequency")
        plt.show()

# ======================================
# 4️⃣ Category Breakdown
# ======================================

category_columns = ["Valuation_Category", "Debt_Risk", "Growth_Category"]

for col in category_columns:
    if col in df.columns:
        plt.figure()
        df[col].value_counts().plot(kind='bar')
        plt.title(f"{col} Distribution")
        plt.xlabel(col)
        plt.ylabel("Count")
        plt.show()

# ======================================
# 5️⃣ Debt vs Profitability Scatter Plot
# ======================================

if "Debt_to_Equity" in df.columns and "ROE" in df.columns:
    plt.figure()
    plt.scatter(df['Debt_to_Equity'], df['ROE'])
    plt.xlabel("Debt to Equity")
    plt.ylabel("ROE")
    plt.title("Debt vs Profitability")
    plt.show()

print("\nEDA Completed Successfully.")