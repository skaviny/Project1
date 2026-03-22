import pandas as pd

df=pd.read_csv("data/processed/Cleaned_data.csv")

def category_performance(df):
    category_data = df.groupby("Category")["Purchase_Amount"].agg(["sum", "mean", "count"])
    sorted_category = category_data.sort_values(by="sum", ascending=False)
    return sorted_category

def city_performance(df):
    city_data = df.groupby("City")["Purchase_Amount"].agg(["sum", "mean", "count"])
    sorted_city = city_data.sort_values(by="sum", ascending=False)
    return sorted_city

def payment_analysis(df):
    payment_data = df.groupby("Payment_Method")["Purchase_Amount"].agg(["sum", "mean", "count"])
    sorted_payment = payment_data.sort_values(by="sum", ascending=False)
    return sorted_payment

def monthly_sales_trend(df):
    temp_df = df.copy()
    temp_df["Month"] = temp_df["Purchase_Date"].dt.month
    monthly_data = temp_df.groupby("Month")["Purchase_Amount"].sum()
    return monthly_data