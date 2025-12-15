import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from analysis import load_and_merge_data


def question_13():
    """
    Analyze the lifetime value of customers acquired in different months.

    Returns:
    --------
    pd.DataFrame: Lifetime value analysis by acquisition month.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 13: LIFETIME VALUE ANALYSIS BY ACQUISITION MONTH")
    print("=" * 100 + "\n")

    # Create a 'CohortMonth' column based on the first purchase month
    merged_data["CohortMonth"] = (
        merged_data.groupby("CustomerID")["Transaction_Date"]
        .transform("min")
        .dt.to_period("M")
    )

    # Group by CohortMonth to calculate lifetime value
    lifetime_value = (
        merged_data.groupby("CohortMonth")
        .agg({"Transaction_Revenue": "sum", "CustomerID": pd.Series.nunique})
        .rename(
            columns={
                "Transaction_Revenue": "Total_Revenue",
                "CustomerID": "Customer_Count",
            }
        )
        .reset_index()
    )

    # Calculate average lifetime value per customer
    lifetime_value["Avg_Lifetime_Value"] = (
        lifetime_value["Total_Revenue"] / lifetime_value["Customer_Count"]
    )

    print("\nLifetime Value Analysis:")
    print(lifetime_value)

    # Visualization: Lifetime Value by Acquisition Month
    plt.figure(figsize=(12, 8))
    sns.barplot(
        x=lifetime_value["CohortMonth"].astype(str),
        y=lifetime_value["Avg_Lifetime_Value"],
        hue=lifetime_value["CohortMonth"].astype(str),
        palette="coolwarm",
        legend=False,
    )
    plt.title(
        "Average Lifetime Value by Acquisition Month", fontsize=14, fontweight="bold"
    )
    plt.xlabel("Acquisition Month", fontweight="bold")
    plt.ylabel("Average Lifetime Value ($)", fontweight="bold")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("plots/q13_lifetime_value.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: plots/q13_lifetime_value.png")
    plt.show()

    # Strategic Recommendations
    print("\nStrategic Recommendations:")
    print(
        "- Focus on acquisition months with high lifetime value to replicate success."
    )
    print("- Analyze factors contributing to lower lifetime value in certain months.")
    print(
        "- Develop targeted retention strategies for customers acquired in low-value months."
    )

    return lifetime_value


if __name__ == "__main__":
    lifetime_value_analysis = question_13()
