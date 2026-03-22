import matplotlib.pyplot as plt
from module import analysis

def plot_category_performance(df):
    category_data = analysis.category_performance(df)
    plt.figure()
    plt.bar(category_data.index,category_data["sum"],edgecolor="black",label="Sales")
    plt.title("Category Performance")
    plt.xlabel("Category")
    plt.ylabel("Total Purchase Amount")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    return plt

def plot_city_performance(df):
    city_data = analysis.city_performance(df)
    plt.figure()
    plt.bar(city_data.index,city_data["sum"],edgecolor="black",label="Sales")
    plt.title("City Performance")
    plt.xlabel("City")
    plt.ylabel("Total Purchase Amount")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    return plt

def plot_payment_analysis(df):
    payment_data = analysis.payment_analysis(df)
    plt.figure()
    plt.bar(payment_data.index,payment_data["sum"],edgecolor="black",label="Sales")
    plt.title("Payment Method Analysis")
    plt.xlabel("Payment Method")
    plt.ylabel("Total Purchase Amount")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    return plt

def plot_monthly_trend(df):
    monthly_data = analysis.monthly_sales_trend(df)
    plt.figure()
    plt.plot(monthly_data.index,monthly_data.values,linestyle='-',linewidth=2,marker='o',markersize=8,label="Monthly Sales")
    plt.title("Monthly Sales Trend")
    plt.xlabel("Month")
    plt.ylabel("Total Purchase Amount")
    plt.legend()
    plt.tight_layout()
    return plt