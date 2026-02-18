# portfolio_simulation.py

import pandas as pd
import os

INITIAL_CAPITAL = 100000  # ₹1,00,000 investment
TOP_N = 5


def load_top_stocks():
    ranked_df = pd.read_csv("data/ranked_stocks.csv")
    top_stocks = ranked_df.sort_values(by="Rank").head(TOP_N)["Stock"].tolist()
    return top_stocks


def load_price_data(stock):
    file_path = f"data/{stock}.csv"

    if os.path.exists(file_path):
        # Read CSV properly (first column = date index)
        df = pd.read_csv(file_path, index_col=0)

        # Convert index to datetime
        df.index = pd.to_datetime(df.index, format="%Y-%m-%d", errors="coerce")

        # Remove rows where date failed
        df = df[~df.index.isna()]

        return df
    else:
        print(f"File not found for {stock}")
        return None


def simulate_portfolio():
    top_stocks = load_top_stocks()
    print("Top Stocks Selected:", top_stocks)

    portfolio_df = pd.DataFrame()

    for stock in top_stocks:
        df = load_price_data(stock)

        if df is not None and "Close" in df.columns:

            # Keep only Close column
            df = df[["Close"]].copy()

            # Force numeric conversion
            df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

            # Remove invalid rows
            df.dropna(inplace=True)

            # Rename column to stock name
            df.rename(columns={"Close": stock}, inplace=True)

            # Merge into portfolio dataframe
            portfolio_df = pd.concat([portfolio_df, df], axis=1)

    # Drop rows where any stock is missing
    portfolio_df.dropna(inplace=True)

    if portfolio_df.empty:
        print("Portfolio data is empty. Check your CSV files.")
        return

    # Calculate daily returns
    returns = portfolio_df.pct_change().dropna()

    # Equal weighted return
    portfolio_returns = returns.mean(axis=1)

    # Calculate cumulative portfolio value
    cumulative_returns = (1 + portfolio_returns).cumprod()
    portfolio_value = INITIAL_CAPITAL * cumulative_returns

    final_value = portfolio_value.iloc[-1]
    total_return = ((final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL) * 100

    print("\nInitial Capital:", INITIAL_CAPITAL)
    print("Final Portfolio Value:", round(final_value, 2))
    print("Total Return (%):", round(total_return, 2))

    return portfolio_value


if __name__ == "__main__":
    simulate_portfolio()

