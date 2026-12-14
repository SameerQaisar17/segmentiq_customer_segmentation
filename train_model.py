import os
import json
import joblib
import numpy as np

from sklearn.cluster import KMeans
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

from preprocessing import (
    load_and_clean_data,
    get_model_features,
    FEATURE_COLUMNS
)


def train_model():

    os.makedirs("models", exist_ok=True)

    df = load_and_clean_data()
    X = get_model_features(df)

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("kmeans", KMeans(
            n_clusters=4,
            random_state=42,
            n_init=10
        ))
    ])

    labels = model.fit_predict(X)

    kmeans = model.named_steps["kmeans"]

    centers = model.named_steps[
        "scaler"
    ].inverse_transform(kmeans.cluster_centers_)

    income_index = FEATURE_COLUMNS.index(
        "AnnualIncome"
    )

    spending_index = FEATURE_COLUMNS.index(
        "SpendingScore"
    )

    income_median = np.median(
        centers[:, income_index]
    )

    spending_median = np.median(
        centers[:, spending_index]
    )

    segment_mapping = {}

    for cluster_id, center in enumerate(centers):

        high_income = (
            center[income_index] >= income_median
        )

        high_spending = (
            center[spending_index] >= spending_median
        )

        if high_income and high_spending:
            name = "Premium Customers"

        elif high_income and not high_spending:
            name = "High-Income Savers"

        elif not high_income and high_spending:
            name = "Enthusiastic Spenders"

        else:
            name = "Budget-Conscious Customers"

        segment_mapping[str(cluster_id)] = name

    score = silhouette_score(
        model.named_steps["scaler"].transform(X),
        labels
    )

    metrics = {
        "clusters": 4,
        "silhouette_score": round(
            float(score), 4
        ),
        "inertia": round(
            float(kmeans.inertia_), 2
        ),
        "segment_mapping": segment_mapping
    }

    joblib.dump(
        {
            "model": model,
            "segment_mapping": segment_mapping,
            "features": FEATURE_COLUMNS
        },
        "models/segment_model.pkl"
    )

    with open(
        "models/metrics.json",
        "w"
    ) as file:

        json.dump(
            metrics,
            file,
            indent=4
        )

    print("Model trained successfully!")
    print("Number of clusters: 4")
    print(
        f"Silhouette Score: {score:.4f}"
    )

    print("\nCustomer segments:")

    for name in segment_mapping.values():
        print("-", name)


if __name__ == "__main__":
    train_model()