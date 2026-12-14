import os
import numpy as np
import pandas as pd

np.random.seed(42)

def generate_customers():

    customers = []
    customer_id = 1001

    segments = [
        {
            "name": "Premium",
            "count": 250,
            "income": (90, 150),
            "spending": (70, 100),
            "frequency": (8, 20),
            "order_value": (80, 200),
            "age": (25, 60)
        },
        {
            "name": "High Income",
            "count": 250,
            "income": (90, 150),
            "spending": (10, 45),
            "frequency": (1, 8),
            "order_value": (40, 120),
            "age": (30, 65)
        },
        {
            "name": "Enthusiastic",
            "count": 250,
            "income": (20, 65),
            "spending": (65, 100),
            "frequency": (5, 15),
            "order_value": (30, 100),
            "age": (18, 45)
        },
        {
            "name": "Budget",
            "count": 250,
            "income": (20, 65),
            "spending": (10, 50),
            "frequency": (1, 7),
            "order_value": (15, 60),
            "age": (18, 60)
        }
    ]

    for segment in segments:

        for _ in range(segment["count"]):

            customers.append({
                "CustomerID": customer_id,
                "Gender": np.random.choice(
                    ["Male", "Female"]
                ),
                "Age": np.random.randint(
                    segment["age"][0],
                    segment["age"][1] + 1
                ),
                "AnnualIncome": round(
                    np.random.uniform(
                        *segment["income"]
                    ), 2
                ),
                "SpendingScore": np.random.randint(
                    segment["spending"][0],
                    segment["spending"][1] + 1
                ),
                "PurchaseFrequency": np.random.randint(
                    segment["frequency"][0],
                    segment["frequency"][1] + 1
                ),
                "AverageOrderValue": round(
                    np.random.uniform(
                        *segment["order_value"]
                    ), 2
                )
            })

            customer_id += 1

    df = pd.DataFrame(customers)

    os.makedirs("data", exist_ok=True)

    df = df.sample(
        frac=1,
        random_state=42
    ).reset_index(drop=True)

    df.to_csv(
        "data/customers.csv",
        index=False
    )

    print("Customer dataset generated successfully!")
    print(f"Total customers: {len(df)}")


if __name__ == "__main__":
    generate_customers()