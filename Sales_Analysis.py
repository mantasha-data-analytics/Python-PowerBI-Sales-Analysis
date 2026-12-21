import pandas as pd

df = pd.read_excel("Sales_Data.xlsx")

print(df.head())

df["Total Sales"] = df["Quantity"] * df["Price"]

print("Total Sales:", df["Total Sales"].sum())

print(df.groupby("Product")["Total Sales"].sum())

df.to_excel("Cleaned_Sales_Data.xlsx", index=False)

print("Analysis Completed!")
