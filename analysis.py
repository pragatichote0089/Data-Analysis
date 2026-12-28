import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Display first 5 rows
print("Sales Data:")
print(df.head())

# Total sales by category
category_sales = df.groupby("Category")["Sales"].sum()

print("\nTotal Sales by Category:")
print(category_sales)

# Create bar chart
category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()
plt.savefig("sales_chart.png")