import streamlit as st
import requests
import pandas as pd

st.set_page_config(
    page_title="SuperKart Sales Prediction",
    page_icon="🛒"
)

st.title("🛒 SuperKart Sales Prediction")

backend_url = st.text_input(
    "Backend API URL",
    value="http://backend:7860"
)

st.header("Single Prediction")

product_weight = st.number_input(
    "Product Weight",
    min_value=0.0,
    value=12.66
)

sugar = st.selectbox(
    "Product Sugar Content",
    ["Low Sugar", "Regular", "No Sugar"]
)

allocated_area = st.number_input(
    "Product Allocated Area",
    min_value=0.0,
    value=0.027
)

mrp = st.number_input(
    "Product MRP",
    min_value=0.0,
    value=117.08
)

store_size = st.selectbox(
    "Store Size",
    ["Small", "Medium", "High"]
)

city_type = st.selectbox(
    "City Type",
    ["Tier 1", "Tier 2", "Tier 3"]
)

store_type = st.selectbox(
    "Store Type",
    [
        "Departmental Store",
        "Supermarket Type1",
        "Supermarket Type2",
        "Food Mart"
    ]
)

product_id_char = st.selectbox(
    "Product ID Category",
    ["FD", "NC", "DR"]
)

store_age = st.number_input(
    "Store Age",
    min_value=0,
    value=16
)

product_category = st.selectbox(
    "Product Category",
    ["Perishables", "Non Perishables"]
)

if st.button("Predict Sales"):

    payload = {
        "Product_Weight": product_weight,
        "Product_Sugar_Content": sugar,
        "Product_Allocated_Area": allocated_area,
        "Product_MRP": mrp,
        "Store_Size": store_size,
        "Store_Location_City_Type": city_type,
        "Store_Type": store_type,
        "Product_Id_char": product_id_char,
        "Store_Age_Years": store_age,
        "Product_Type_Category": product_category
    }

    try:

        response = requests.post(
            backend_url + "/v1/predict",
            json=payload,
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            st.success(
                f"Predicted Sales: "
                f"${result['predicted_sales']:,.2f}"
            )

        else:
            st.error(
                f"Backend error {response.status_code}: "
                f"{response.text}"
            )

    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to backend: {e}"
        )
