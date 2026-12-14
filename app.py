import os
import json
import joblib

import pandas as pd

from flask import (
    Flask,
    render_template,
    request
)

from preprocessing import load_and_clean_data
from analysis import get_dashboard_data


app = Flask(__name__)

model_bundle = None
metrics = None


def load_resources():

    global model_bundle, metrics

    model_bundle = joblib.load(
        "models/segment_model.pkl"
    )

    with open(
        "models/metrics.json",
        "r"
    ) as file:

        metrics = json.load(file)


@app.route("/")
def home():

    return render_template("index.html")


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():

    df = load_and_clean_data()

    model = model_bundle["model"]

    mapping = model_bundle["segment_mapping"]

    df["Cluster"] = model.predict(
        df[model_bundle["features"]]
    )

    df["Segment"] = df["Cluster"].astype(str).map(
        mapping
    )

    data = get_dashboard_data(df)

    prediction = None
    error = None

    if request.method == "POST":

        try:

            customer = {
                "Age": float(request.form["age"]),
                "AnnualIncome": float(
                    request.form["income"]
                ),
                "SpendingScore": float(
                    request.form["spending"]
                ),
                "PurchaseFrequency": float(
                    request.form["frequency"]
                ),
                "AverageOrderValue": float(
                    request.form["order_value"]
                )
            }

            if not 18 <= customer["Age"] <= 100:
                raise ValueError("Age must be between 18 and 100.")

            if not 0 <= customer["AnnualIncome"] <= 500:
                raise ValueError("Income must be between 0 and 500.")

            if not 0 <= customer["SpendingScore"] <= 100:
                raise ValueError("Spending score must be between 0 and 100.")

            if not 0 <= customer["PurchaseFrequency"] <= 100:
                raise ValueError("Purchase frequency must be between 0 and 100.")

            if not 0 <= customer["AverageOrderValue"] <= 10000:
                raise ValueError("Order value must be between 0 and 10,000.")

            input_df = pd.DataFrame(
                [customer],
                columns=model_bundle["features"]
            )

            cluster = int(
                model.predict(input_df)[0]
            )

            prediction = {
                "segment": mapping[str(cluster)],
                "cluster": cluster
            }

        except (ValueError, KeyError):
            error = (
                "Please enter valid customer information "
                "within the allowed ranges."
            )

    return render_template(
        "dashboard.html",
        data=data,
        metrics=metrics,
        prediction=prediction,
        error=error
    )


if __name__ == "__main__":

    if not os.path.exists(
        "models/segment_model.pkl"
    ):
        raise FileNotFoundError(
            "Please run train_model.py first."
        )

    load_resources()

    app.run(debug=True)