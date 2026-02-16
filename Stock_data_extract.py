import yfinance as yf
import pandas as pd

# Choose stock (Example: TCS - Indian stock)
stock = yf.download("TCS.NS", start="2023-01-01", end="2024-12-31")

# Reset index to make Date a column
stock.reset_index(inplace=True)

# Save to CSV
stock.to_csv("tcs_stock_data.csv", index=False)

print("Stock data saved successfully!")
