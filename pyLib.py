# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import requests

# Step 1: Fetch sample data from a public API (Bitcoin prices)
url = "https://api.coindesk.com/v1/bpi/historical/close.json"
response = requests.get(url)
data = response.json()

# Step 2: Convert the JSON data to a pandas DataFrame
df = pd.DataFrame(list(data["bpi"].items()), columns=["Date", "Price (USD)"])
df["Date"] = pd.to_datetime(df["Date"])
df.set_index("Date", inplace=True)

# Step 3: Use numpy to calculate a 7-day moving average
df["7-Day Avg"] = np.round(df["Price (USD)"].rolling(window=7).mean(), 2)

# Step 4: Visualize the data with matplotlib
plt.figure(figsize=(10, 5))
plt.plot(df.index, df["Price (USD)"], label="Daily Price", color="blue")
plt.plot(df.index, df["7-Day Avg"], label="7-Day Moving Avg", color="orange")
plt.title("Bitcoin Price (Last 30 Days)")
plt.xlabel("Date")
plt.ylabel("Price in USD")
plt.legend()
plt.grid(True)
plt.show()