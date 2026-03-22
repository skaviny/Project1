import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor


df=pd.read_csv("data/processed/Cleaned_data.csv")

def model_selection(df):
    target = df["Purchase_Amount"]

    if target.dtype in ["int64", "float64"]:
        problem_type = "regression"
        model = LinearRegression()
    else:
        problem_type = "classification"
        model = KNeighborsRegressor()

    return {
        "problem_type": problem_type,
        "model": model
    }