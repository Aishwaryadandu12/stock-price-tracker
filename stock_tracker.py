import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf

print("Stock Price Tracker")

# user input
stock_symbol = input("Enter stock symbol (example: AAPL, TSLA, INFY): ")

# download stock data
data = yf.download(stock_symbol, period="6mo")

print(data.head())

# plot stock closing price
plt.figure()
plt.plot(data['Close'])
plt.title(f"{stock_symbol} Stock Price (Last 6 Months)")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.show()