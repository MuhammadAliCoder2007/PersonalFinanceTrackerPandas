import numpy as np
import pandas as pd

df = pd.read_csv("transactions.csv")

# print(df.head())
# print(df.shape)
# print(df.columns)
# print(df.info())

expenses = df[df["Amount"]<0]["Amount"].sum()
income = df[df["Amount"]>0]["Amount"].sum()
balance = df["Amount"].sum()

# print(f"{balance:.2f}")
# print(income["Amount"].sum())

spending = (
    df[df["Amount"]<0]
    .groupby("Category")["Amount"].sum()
    
)
# print(spending)
# print(spending.abs().idxmax())

df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.to_period("M")
monthly = (
    df
    .groupby("Month")["Amount"].sum()
)
# print(df.head())
# print(monthly)

print("===FINANCE SUMMARY===")
print(f"Income: {income:.2f}")
print(f"Expenses: {expenses:.2f}")
print(f"Balance: {balance:.2f}")

