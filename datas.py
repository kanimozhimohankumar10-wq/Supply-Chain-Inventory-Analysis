import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv("inventory_data.csv")

# Inventory Value
df["Inventory_Value"] = df["Stock_Level"] * df["Unit_Cost"]

# Reorder Status
df["Status"] = df.apply(
    lambda x: "Reorder Needed"
    if x["Stock_Level"] <= x["Reorder_Level"]
    else "Available",
    axis=1
)

print("\nInventory Analysis")
print(df[["Product_Name", "Stock_Level",
          "Reorder_Level", "Status"]])

print("\nTotal Inventory Value")
print("₹", df["Inventory_Value"].sum())

# Top Demand Products
top_products = df.sort_values(
    by="Monthly_Demand",
    ascending=False
)

print("\nTop 5 High Demand Products")
print(top_products[["Product_Name",
                    "Monthly_Demand"]].head())

# Visualization
plt.figure(figsize=(10,5))
plt.bar(df["Product_Name"],
        df["Monthly_Demand"])
plt.xticks(rotation=45)
plt.title("Monthly Demand by Product")
plt.ylabel("Demand")
plt.show()