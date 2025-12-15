import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings

warnings.filterwarnings("ignore")

from analysis import load_and_merge_data

"""
Question 10: Customer Segmentation using RFM Analysis
======================================================
Segment customers into Premium, Gold, Silver, and Standard groups using RFM analysis.
Develop targeted strategies for retention and revenue improvement.
"""


def question_10():
    """
    Perform RFM analysis to segment customers and develop targeted strategies.

    Returns:
    --------
    tuple: (rfm_scores, customer_segments)
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 10: CUSTOMER SEGMENTATION USING RFM ANALYSIS")
    print("=" * 100 + "\n")

    # Calculate Recency, Frequency, and Monetary metrics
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

    # Assign RFM scores
    rfm["R_Score"] = pd.qcut(rfm["Recency"], 4, labels=[4, 3, 2, 1])
    rfm["F_Score"] = pd.qcut(
        rfm["Frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]
    )
    rfm["M_Score"] = pd.qcut(rfm["Monetary"], 4, labels=[1, 2, 3, 4])

    # Combine RFM scores
    rfm["RFM_Score"] = (
        rfm["R_Score"].astype(str)
        + rfm["F_Score"].astype(str)
        + rfm["M_Score"].astype(str)
    )

    # Segment customers based on RFM scores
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

    # Summary of segments
    segment_summary = (
        rfm.groupby("Segment")
        .agg({
            "CustomerID": "count",
            "Recency": "mean",
            "Frequency": "mean",
            "Monetary": "mean",
        })
        .rename(columns={"CustomerID": "Customer_Count"})
        .reset_index()
    )

    print("\nSegment Summary:")
    print(segment_summary)

    # Combined Visualization: Segment Distribution and Monetary Value
    fig, axes = plt.subplots(1, 2, figsize=(18, 6))

    # Plot 1: Segment Distribution
    sns.barplot(
        ax=axes[0],
        x=segment_summary["Segment"],
        y=segment_summary["Customer_Count"],
        hue=segment_summary["Segment"],
        palette="viridis",
        legend=False,
    )
    axes[0].set_title("Customer Segment Distribution", fontsize=14, fontweight="bold")
    axes[0].set_xlabel("Segment", fontweight="bold")
    axes[0].set_ylabel("Customer Count", fontweight="bold")

    # Plot 2: Monetary Value by Segment
    sns.barplot(
        ax=axes[1],
        x=segment_summary["Segment"],
        y=segment_summary["Monetary"],
        hue=segment_summary["Segment"],
        palette="coolwarm",
        legend=False,
    )
    axes[1].set_title(
        "Average Monetary Value by Segment", fontsize=14, fontweight="bold"
    )
    axes[1].set_xlabel("Segment", fontweight="bold")
    axes[1].set_ylabel("Average Monetary Value ($)", fontweight="bold")

    plt.tight_layout()
    plt.savefig("q10_combined_visualization.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: q10_combined_visualization.png")
    plt.show()

    # Strategic Recommendations
    print("\nStrategic Recommendations:")
    print("- Premium: Focus on loyalty programs and exclusive offers.")
    print("- Gold: Upsell and cross-sell opportunities.")
    print("- Silver: Encourage repeat purchases with targeted discounts.")
    print("- Standard: Increase engagement through personalized marketing.")

    return rfm, segment_summary


if __name__ == "__main__":
    rfm_scores, customer_segments = question_10()
