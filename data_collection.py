# data_collection.py

import yfinance as yf
import os

def get_nifty50_stocks():
    """
    Official NIFTY 50 stock symbols (stable version)
    """
    print("Loading NIFTY 50 stock list...")

    symbols = [
        "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "INFY.NS", "ICICIBANK.NS",
        "HINDUNILVR.NS", "ITC.NS", "SBIN.NS", "BHARTIARTL.NS", "KOTAKBANK.NS",
        "LT.NS", "AXISBANK.NS", "ASIANPAINT.NS", "HCLTECH.NS", "MARUTI.NS",
        "BAJFINANCE.NS", "SUNPHARMA.NS", "TITAN.NS", "ULTRACEMCO.NS",
        "NESTLEIND.NS", "WIPRO.NS", "ONGC.NS", "POWERGRID.NS",
        "NTPC.NS", "TATAMOTORS.NS", "JSWSTEEL.NS", "ADANIENT.NS",
        "ADANIPORTS.NS", "COALINDIA.NS", "TECHM.NS", "BAJAJFINSV.NS",
        "HDFCLIFE.NS", "SBILIFE.NS", "BRITANNIA.NS", "CIPLA.NS",
        "DRREDDY.NS", "INDUSINDBK.NS", "EICHERMOT.NS", "GRASIM.NS",
        "TATASTEEL.NS", "HEROMOTOCO.NS", "UPL.NS", "DIVISLAB.NS",
        "BAJAJ-AUTO.NS", "APOLLOHOSP.NS", "HINDALCO.NS",
        "SHREECEM.NS", "LTIM.NS", "M&M.NS"
    ]

    print(f"Loaded {len(symbols)} stocks.")
    return symbols


def download_stock_data(stock_list, start_date="2023-01-01"):
    """
    Download historical stock data
    """

    print("\nDownloading stock data...")

    if not os.path.exists("data"):
        os.makedirs("data")

    for stock in stock_list:
        try:
            print(f"Downloading {stock}...")
            data = yf.download(stock, start=start_date, progress=False)

            if not data.empty:
                data.to_csv(f"data/{stock}.csv")
                print(f"Saved {stock}")
            else:
                print(f"No data found for {stock}")

        except Exception as e:
            print(f"Error downloading {stock}: {e}")

    print("\nAll downloads completed.")


if __name__ == "__main__":

    nifty50_stocks = get_nifty50_stocks()

    download_stock_data(nifty50_stocks)

    print("\nData Collection Completed Successfully 🚀")
