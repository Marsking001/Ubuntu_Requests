# Import libraries
import numpy as np
import pandas as pd
import requests
import matplotlib.pyplot as plt

# --- Task 1: Create a NumPy array and calculate the mean ---
arr = np.arange(1, 11)  # Numbers from 1 to 10
mean_value = np.mean(arr)
print("Task 1 - NumPy Array:", arr)
print("Mean of array:", mean_value, "\n")

# --- Task 2: Load a small dataset into a pandas DataFrame ---
data = {
    "Name": ["Alice", "Bob", "Charlie", "David", "Ella"],
    "Age": [25, 30, 35, 40, 28],
    "Salary": [50000, 54000, 58000, 60000, 52000]
}
df = pd.DataFrame(data)
print("Task 2 - DataFrame:\n", df, "\n")
print("Summary Statistics:\n", df.describe(), "\n")

# --- Task 3: Fetch data from a public API using requests ---
url = "https://api.coindesk.com/v1/bpi/currentprice.json"
response = requests.get(url)
data = response.json()

# Extract and print the current Bitcoin price in USD
btc_price = data["bpi"]["USD"]["rate"]
print("Task 3 - Current Bitcoin Price (USD):", btc_price, "\n")

# --- Task 4: Plot a simple line graph using matplotlib ---
numbers = [1, 2, 3, 4, 5]
squares = [n**2 for n in numbers]

plt.plot(numbers, squares, marker="o", color="green", linestyle="-")
plt.title("Simple Line Graph: Squares of Numbers")
plt.xlabel("Number")
plt.ylabel("Square")
plt.grid(True)
plt.show()
