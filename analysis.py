import pandas as pd


def get_dashboard_data(df):

    total_customers = len(df)

    segment_counts = (
        df["Segment"]
        .value_counts()
    )

    segment_labels = (
        segment_counts.index.tolist()
    )

    segment_values = (
        segment_counts.values.tolist()
    )

    summary = (
        df.groupby("Segment")
        .agg(
            Customers=("CustomerID", "count"),
            AverageIncome=("AnnualIncome", "mean"),
            AverageSpending=("SpendingScore", "mean"),
            AverageAge=("Age", "mean"),
            AverageFrequency=("PurchaseFrequency", "mean")
        )
        .round(2)
        .reset_index()
    )

    average_income = round(
        df["AnnualIncome"].mean(), 2
    )

    average_spending = round(
        df["SpendingScore"].mean(), 2
    )

    average_age = round(
        df["Age"].mean(), 1
    )

    largest_segment = segment_counts.idxmax()

    highest_spending = (
        summary.loc[
            summary["AverageSpending"].idxmax(),
            "Segment"
        ]
    )

    insights = [
        f"{largest_segment} represent the largest customer group.",

        f"{highest_spending} have the highest average spending score.",

        f"The average annual customer income is ${average_income:,.2f}.",

        f"The overall average spending score is {average_spending:.1f} out of 100."
    ]

    age_groups = pd.cut(
        df["Age"],
        bins=[0, 25, 35, 45, 55, 100],
        labels=[
            "18-25",
            "26-35",
            "36-45",
            "46-55",
            "56+"
        ]
    )

    age_counts = (
        age_groups.value_counts()
        .sort_index()
    )

    return {
        "total_customers": total_customers,
        "average_income": average_income,
        "average_spending": average_spending,
        "average_age": average_age,
        "segment_labels": segment_labels,
        "segment_values": segment_values,
        "summary": summary.to_dict(
            orient="records"
        ),
        "age_labels": [
            str(x) for x in age_counts.index
        ],
        "age_values": [
            int(x) for x in age_counts.values
        ],
        "income_values": [
            float(x) for x in df["AnnualIncome"]
        ],
        "spending_values": [
            float(x) for x in df["SpendingScore"]
        ],
        "insights": insights
    }