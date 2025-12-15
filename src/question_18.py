import pandas as pd
import scipy.stats as stats
import matplotlib.pyplot as plt
import seaborn as sns
from analysis import load_and_merge_data


def question_18():
    """
    Evaluate how taxes and delivery charges influence customer spending behavior.

    Returns:
    --------
    dict: Results of the statistical test and insights.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 18: INFLUENCE OF TAXES AND DELIVERY CHARGES ON CUSTOMER SPENDING")
    print("=" * 100 + "\n")

    # Null and Alternative Hypotheses
    print(
        "Null Hypothesis (H0): Taxes and delivery charges have no significant effect on customer spending."
    )
    print(
        "Alternative Hypothesis (H1): Taxes and delivery charges have a significant effect on customer spending."
    )

    # Dynamically adjust labels to match the number of bins
    num_bins = len(
        pd.qcut(merged_data["Delivery_Charges"], q=4, duplicates="drop").cat.categories
    )
    labels = ["Tier " + str(i + 1) for i in range(num_bins)]

    # Group data by delivery charge tiers and calculate average spending
    merged_data["Delivery_Charge_Tier"] = pd.qcut(
        merged_data["Delivery_Charges"],
        q=4,
        labels=labels,
        duplicates="drop",  # Drop duplicate bin edges
    )
    # Update to use the correct column name for customer spending
    spending_data = [
        merged_data[merged_data["Delivery_Charge_Tier"] == tier]["Total_Revenue"]
        for tier in merged_data["Delivery_Charge_Tier"].unique()
    ]

    # Perform One-Way ANOVA
    f_stat, p_value = stats.f_oneway(*spending_data)
    print(f"F-Statistic: {f_stat:.4f}, P-Value: {p_value:.4f}")

    # Conclusion
    if p_value < 0.05:
        print(
            "Conclusion: Significant effect of taxes and delivery charges on customer spending."
        )
    else:
        print(
            "Conclusion: No significant effect of taxes and delivery charges on customer spending."
        )

    # Visualization
    plt.figure(figsize=(10, 6))
    sns.boxplot(
        x="Delivery_Charge_Tier",
        y="Transaction_Revenue",
        data=merged_data,
        palette="coolwarm",
    )
    plt.title("Customer Spending Across Delivery Charge Tiers")
    plt.xlabel("Delivery Charge Tier")
    plt.ylabel("Transaction Revenue")
    plt.show()

    # Debugging: Print column names to verify the correct column name for revenue
    print("Columns in merged_data:", merged_data.columns)

    # Return results as a dictionary
    return {"f_statistic": f_stat, "p_value": p_value, "significant": p_value < 0.05}


if __name__ == "__main__":
    analysis_results = question_18()
    print("\nAnalysis Results:", analysis_results)
