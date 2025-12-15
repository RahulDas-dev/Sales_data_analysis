import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

from analysis import load_and_merge_data

"""
Question 9: Marketing Campaign Effectiveness Analysis
=======================================================
Evaluate the effectiveness of marketing campaigns by comparing marketing spend to revenue generated.
Identify opportunities to reallocate resources for better results.
"""


def question_9():
    """
    Analyze marketing campaign effectiveness.

    Returns:
    --------
    tuple: (campaign_metrics, efficiency_analysis)
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 9: MARKETING CAMPAIGN EFFECTIVENESS ANALYSIS")
    print("=" * 100 + "\n")

    # Load Marketing Spend data
    dataset_dir = Path(
        "C:/Users/rdas6/OneDrive/Desktop/codespace/scaler/Business_case_study_1/datasets"
    )
    marketing_spend = pd.read_csv(dataset_dir / "Marketing_Spend.csv")
    marketing_spend["Date"] = pd.to_datetime(marketing_spend["Date"])
    marketing_spend["Month"] = marketing_spend["Date"].dt.to_period("M")

    # Calculate monthly revenue
    merged_data["Transaction_Revenue"] = (
        merged_data["Quantity"] * merged_data["Avg_Price"]
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    monthly_revenue = (
        merged_data.groupby("Month").agg({"Transaction_Revenue": "sum"}).reset_index()
    )
    monthly_revenue.columns = ["Month", "Total_Revenue"]

    # Calculate monthly marketing spend
    monthly_marketing = (
        marketing_spend.groupby("Month")
        .agg({"Offline_Spend": "sum", "Online_Spend": "sum"})
        .reset_index()
    )
    monthly_marketing["Total_Spend"] = (
        monthly_marketing["Offline_Spend"] + monthly_marketing["Online_Spend"]
    )

    # Merge revenue and spend data
    campaign_metrics = pd.merge(
        monthly_revenue, monthly_marketing, on="Month", how="inner"
    )

    # Calculate spend as a percentage of revenue
    campaign_metrics["Spend_Percent"] = (
        campaign_metrics["Total_Spend"] / campaign_metrics["Total_Revenue"]
    ) * 100

    # Efficiency analysis
    campaign_metrics["Efficiency_Ratio"] = (
        campaign_metrics["Total_Revenue"] / campaign_metrics["Total_Spend"]
    )

    print("\nCampaign Metrics Summary:")
    print(campaign_metrics.head())

    # Identify high-efficiency and low-efficiency months
    efficiency_mean = campaign_metrics["Efficiency_Ratio"].mean()
    efficiency_std = campaign_metrics["Efficiency_Ratio"].std()

    campaign_metrics["Efficiency_Category"] = "Normal"
    campaign_metrics.loc[
        campaign_metrics["Efficiency_Ratio"] > efficiency_mean + efficiency_std,
        "Efficiency_Category",
    ] = "High Efficiency"
    campaign_metrics.loc[
        campaign_metrics["Efficiency_Ratio"] < efficiency_mean - efficiency_std,
        "Efficiency_Category",
    ] = "Low Efficiency"

    high_efficiency = campaign_metrics[
        campaign_metrics["Efficiency_Category"] == "High Efficiency"
    ]
    low_efficiency = campaign_metrics[
        campaign_metrics["Efficiency_Category"] == "Low Efficiency"
    ]

    print("\nHigh Efficiency Months:")
    print(high_efficiency)

    print("\nLow Efficiency Months:")
    print(low_efficiency)

    # Visualization 1: Spend as Percentage of Revenue
    plt.figure(figsize=(12, 6))
    sns.barplot(
        x=campaign_metrics["Month"].astype(str),
        y=campaign_metrics["Spend_Percent"],
        hue=campaign_metrics["Month"].astype(str),
        palette="coolwarm",
        legend=False,
    )
    plt.axhline(
        y=campaign_metrics["Spend_Percent"].mean(),
        color="black",
        linestyle="--",
        label="Average Spend %",
    )
    plt.title(
        "Marketing Spend as Percentage of Revenue", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Month", fontweight="bold")
    plt.ylabel("Spend % of Revenue", fontweight="bold")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("q9_spend_percent_of_revenue.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: q9_spend_percent_of_revenue.png")
    plt.close()

    # Visualization 2: Efficiency Ratio by Month
    plt.figure(figsize=(12, 6))
    sns.barplot(
        x=campaign_metrics["Month"].astype(str),
        y=campaign_metrics["Efficiency_Ratio"],
        hue=campaign_metrics["Month"].astype(str),
        palette="viridis",
        legend=False,
    )
    plt.axhline(
        y=efficiency_mean, color="black", linestyle="--", label="Average Efficiency"
    )
    plt.axhline(
        y=efficiency_mean + efficiency_std,
        color="green",
        linestyle=":",
        label="High Efficiency Threshold",
    )
    plt.axhline(
        y=efficiency_mean - efficiency_std,
        color="red",
        linestyle=":",
        label="Low Efficiency Threshold",
    )
    plt.title("Marketing Efficiency Ratio by Month", fontsize=14, fontweight="bold")
    plt.xlabel("Month", fontweight="bold")
    plt.ylabel("Efficiency Ratio (Revenue/Spend)", fontweight="bold")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.savefig("q9_efficiency_ratio.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: q9_efficiency_ratio.png")
    plt.close()

    # Strategic Recommendations
    print("\nStrategic Recommendations:")
    print("- Focus on high-efficiency months to maximize ROI.")
    print(
        "- Investigate low-efficiency months for potential issues (e.g., overspending, poor targeting)."
    )
    print("- Reallocate resources from low-efficiency to high-efficiency periods.")
    print("- Optimize channel mix (e.g., increase spend on more effective channels).")

    return campaign_metrics, {
        "high_efficiency": high_efficiency,
        "low_efficiency": low_efficiency,
    }


if __name__ == "__main__":
    campaign_metrics, efficiency_analysis = question_9()
