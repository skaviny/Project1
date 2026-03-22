import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import r2_score, mean_squared_error

from .model import model_selection


df = pd.read_csv("data/processed/Cleaned_data.csv")


encoder = LabelEncoder()

for column in df.select_dtypes(include="object").columns:
    df[column] = encoder.fit_transform(df[column])


X = df.drop("Purchase_Amount", axis=1)
y = df["Purchase_Amount"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model_info = model_selection(df)
model = model_info["model"]


model.fit(X_train, y_train)


y_pred = model.predict(X_test)

r2 = r2_score(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)


print("R2 Score:", r2)
print("MSE:", mse)
print("RMSE:", rmse)

result = {
    "model": model,
    "X_test": X_test,
    "y_test": y_test,
    "y_pred": y_pred,
    "r2_score": r2,
    "mse": mse,
    "rmse": rmse
}
