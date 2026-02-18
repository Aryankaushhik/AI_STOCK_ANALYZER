import pandas as pd

df = pd.read_csv("data/stock_fundamental_data.csv")

print("Before Cleaning:")
print(df.isnull().sum())

df = df.dropna()

print("\nAfter Cleaning:")
print(df.isnull().sum())

df.to_csv("data/cleaned_stock_data.csv", index=False)

print("\nCleaned data saved.")