import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
from analysis import load_and_merge_data


def question_17():
    """
    Analyze the relationship between delivery charges and order behavior.

    Returns:
    --------
    dict: Results of the statistical test and insights.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 17: RELATIONSHIP BETWEEN DELIVERY CHARGES AND ORDER BEHAVIOR")
    print("=" * 100 + "\n")

    # Null and Alternative Hypotheses
    print(
        "Null Hypothesis (H0): Delivery charges have no significant effect on order quantities."
    )
    print(
        "Alternative Hypothesis (H1): Delivery charges have a significant effect on order quantities."
    )

    # Dynamically adjust labels to match the number of bins
    num_bins = len(
        pd.qcut(merged_data["Delivery_Charges"], q=4, duplicates="drop").cat.categories
    )
    labels = ["Tier " + str(i + 1) for i in range(num_bins)]

    # Group data by delivery charge tiers and calculate order quantities
    merged_data["Delivery_Charge_Tier"] = pd.qcut(
        merged_data["Delivery_Charges"],
        q=4,
        labels=labels,
        duplicates="drop",  # Drop duplicate bin edges
    )
    order_data = [
        merged_data[merged_data["Delivery_Charge_Tier"] == tier]["Quantity"]
        for tier in merged_data["Delivery_Charge_Tier"].unique()
    ]

    # Debugging: Print column names to verify the correct column name for order quantities
    print("Columns in merged_data:", merged_data.columns)

    # Perform One-Way ANOVA
    f_stat, p_value = stats.f_oneway(*order_data)
    print(f"F-Statistic: {f_stat:.4f}, P-Value: {p_value:.4f}")

    # Conclusion
    if p_value < 0.05:
        print(
            "Conclusion: Significant relationship between delivery charges and order quantities."
        )
    else:
        print(
            "Conclusion: No significant relationship between delivery charges and order quantities."
        )

    # Visualization
    plt.figure(figsize=(10, 6))
    # Update sns.boxplot to remove alpha and properly assign hue
    sns.boxplot(
        x="Delivery_Charge_Tier",
        y="Quantity",  # Corrected column name
        data=merged_data,
        palette="coolwarm",  # Changed color palette
        hue="Delivery_Charge_Tier",  # Assign x variable to hue
        dodge=False,  # Avoid splitting by hue
    )
    plt.title("Order Quantities Across Delivery Charge Tiers")
    plt.xlabel("Delivery Charge Tier")
    plt.ylabel("Order Quantity")
    plt.show()

    # Return results as a dictionary
    return {"f_statistic": f_stat, "p_value": p_value, "significant": p_value < 0.05}


if __name__ == "__main__":
    analysis_results = question_17()
    print("\nAnalysis Results:", analysis_results)
