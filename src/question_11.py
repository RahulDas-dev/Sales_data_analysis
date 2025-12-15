import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from analysis import load_and_merge_data


def question_11():
    """
    Analyze the revenue contribution of each customer segment and provide strategic insights.

    Returns:
    --------
    pd.DataFrame: Revenue contribution by customer segment.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 11: REVENUE CONTRIBUTION BY CUSTOMER SEGMENT")
    print("=" * 100 + "\n")

    # Perform RFM analysis to segment customers
    reference_date = merged_data["Transaction_Date"].max() + pd.Timedelta(days=1)
    rfm = (
        merged_data.groupby("CustomerID")
        .agg({
            "Transaction_Date": lambda x: (reference_date - x.max()).days,
            "Transaction_ID": "count",
            "Transaction_Revenue": "sum",
        })
        .reset_index()
    )

    rfm.columns = ["CustomerID", "Recency", "Frequency", "Monetary"]

    rfm["R_Score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1])
    rfm["F_Score"] = pd.qcut(
        rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]
    )
    rfm["M_Score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4])

    rfm["RFM_Score"] = (
        rfm["R_Score"].astype(str)
        + rfm["F_Score"].astype(str)
        + rfm["M_Score"].astype(str)
    )

    def segment_customer(row):
        if row["RFM_Score"] in ["444", "443", "434", "344"]:
            return "Premium"
        elif row["RFM_Score"] in ["333", "334", "343", "433"]:
            return "Gold"
        elif row["RFM_Score"] in ["222", "223", "232", "322"]:
            return "Silver"
        else:
            return "Standard"

    rfm["Segment"] = rfm.apply(segment_customer, axis=1)

    # Calculate revenue contribution by segment
    revenue_by_segment = (
        rfm.groupby("Segment")
        .agg({"Monetary": "sum"})
        .rename(columns={"Monetary": "Total_Revenue"})
        .reset_index()
    )

    revenue_by_segment["Revenue_Percentage"] = (
        revenue_by_segment["Total_Revenue"]
        / revenue_by_segment["Total_Revenue"].sum()
        * 100
    )

    print("\nRevenue Contribution by Segment:")
    print(revenue_by_segment)

    # Visualization: Revenue Contribution by Segment
    plt.figure(figsize=(10, 6))
    sns.barplot(
        x=revenue_by_segment["Segment"],
        y=revenue_by_segment["Revenue_Percentage"],
        hue=revenue_by_segment["Segment"],
        palette="coolwarm",
        legend=False,
    )
    plt.title(
        "Revenue Contribution by Customer Segment", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Segment", fontweight="bold")
    plt.ylabel("Revenue Contribution (%)", fontweight="bold")
    plt.tight_layout()
    plt.savefig("plots/q11_revenue_contribution.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: plots/q11_revenue_contribution.png")
    plt.show()

    # Strategic Recommendations
    print("\nStrategic Recommendations:")
    print(
        "- Premium: Focus on loyalty programs and exclusive offers to retain high-value customers."
    )
    print("- Gold: Upsell and cross-sell opportunities to increase revenue.")
    print(
        "- Silver: Encourage repeat purchases with targeted discounts and promotions."
    )
    print("- Standard: Increase engagement through personalized marketing campaigns.")

    return revenue_by_segment


if __name__ == "__main__":
    revenue_contribution = question_11()
