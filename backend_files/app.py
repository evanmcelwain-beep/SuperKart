from flask import Flask, request, jsonify
import pandas as pd
import joblib

print("Starting SuperKart API...")
print("Loading model...")

model = joblib.load("superkart_model.joblib")

print("Model loaded successfully!")

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "SuperKart Sales Prediction API is running"
    })


@app.route("/v1/predict", methods=["POST"])
def predict():

    data = request.get_json()

    required_columns = [
        "Product_Weight",
        "Product_Sugar_Content",
        "Product_Allocated_Area",
        "Product_MRP",
        "Store_Size",
        "Store_Location_City_Type",
        "Store_Type",
        "Product_Id_char",
        "Store_Age_Years",
        "Product_Type_Category"
    ]

    missing = [
        col for col in required_columns
        if col not in data
    ]

    if missing:
        return jsonify({
            "error": f"Missing columns: {missing}"
        }), 400

    input_data = pd.DataFrame([data])

    prediction = model.predict(input_data)[0]

    return jsonify({
        "predicted_sales": float(prediction)
    })


@app.route("/v1/predictbatch", methods=["POST"])
def predict_batch():

    if "file" not in request.files:
        return jsonify({
            "error": "CSV file is required"
        }), 400

    file = request.files["file"]

    data = pd.read_csv(file)

    predictions = model.predict(data)

    result = pd.DataFrame({
        "Predicted_Sales": predictions
    })

    return jsonify(
        result.to_dict(orient="records")
    )


if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=7860,
        debug=False
    )
