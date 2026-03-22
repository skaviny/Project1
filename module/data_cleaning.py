import pandas as pd

df=pd.read_csv("data/raw/data.csv")

print(df.shape)
print(df.head())
print(df.tail())
print(df.info())
print(df.describe())


print(df.isnull().sum())

df = df.dropna()
df = df.drop_duplicates()

print(df.isnull().sum())

print(df.dtypes)

df = df.drop("Customer_ID", axis=1)

df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"])

df["Payment_Method"] = df["Payment_Method"].replace("Net Banking", "Net_Banking")

print(df[["Payment_Method","Purchase_Date"]])

df.to_csv("data/processed/Cleaned_data.csv", index=False)