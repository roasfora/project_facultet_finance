
import pandas as pd
import yfinance as yf

# EXTRACT

# Define the tickers for top 5 tech companies
tickers = ["AAPL", "MSFT", "GOOGL", "AMZN", "META"]

# Download recent data (last 10 days for demo)
data = yf.download(tickers, period="10d")

# TRANSFORM

# We'll keep only the closing prices and reset index
df_close = data["Close"].reset_index()

# Rename columns for clarity
df_close.columns = ["Date"] + tickers

# Round prices to 2 decimal places
df_close = df_close.round(2)

# LOAD

df_close.to_csv("tech_stocks.csv", index=False)


