import streamlit as st
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from ml_model.train_model import result

df = pd.read_csv("data/processed/Cleaned_data.csv")

st.title("Sales Prediction App")

model = result["model"]


gender_options = df["Gender"].unique().tolist()
city_options = df["City"].unique().tolist()
product_options = df["Product"].unique().tolist()
category_options = df["Category"].unique().tolist()
payment_options = df["Payment_Method"].unique().tolist()

st.subheader("Enter Customer Details")

age = st.number_input("Age", min_value=18, max_value=100, value=25)
gender = st.selectbox("Gender", gender_options)
city = st.selectbox("City", city_options)
product = st.selectbox("Product", product_options)
category = st.selectbox("Category", category_options)
payment = st.selectbox("Payment Method", payment_options)
purchase_date = st.date_input("Purchase Date")


sample_input = pd.DataFrame({
    "Age": [age],
    "Gender": [gender],
    "City": [city],
    "Product": [product],
    "Category": [category],
    "Purchase_Date": [str(purchase_date)],
    "Payment_Method": [payment]
})


encoder = LabelEncoder()
for column in sample_input.select_dtypes(include="object").columns:
    sample_input[column] = encoder.fit_transform(sample_input[column])

if st.button("Predict Purchase Amount"):
    try:
        prediction = model.predict(sample_input)
        st.success(f"Predicted Purchase Amount: ₹{prediction[0]:.2f}")
    except Exception as e:
        st.error(f"Error in prediction: {str(e)}")