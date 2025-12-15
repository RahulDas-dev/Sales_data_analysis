import scipy.stats as stats

from analysis import load_and_merge_data


def question_15():
    """
    Analyze if purchase behaviors vary significantly across different demographic groups or pricing factors.

    Returns:
    --------
    dict: Results of the statistical tests.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print(
        "QUESTION 15: PURCHASE BEHAVIOR ANALYSIS ACROSS DEMOGRAPHIC GROUPS AND PRICING FACTORS"
    )
    print("=" * 100 + "\n")

    # Analyze purchase behavior across locations
    print("\nAnalysis by Location:")
    print(
        "Null Hypothesis (H0): There is no significant difference in Transaction_Revenue across locations."
    )
    print(
        "Alternative Hypothesis (H1): At least one location has a significantly different Transaction_Revenue."
    )
    locations = merged_data["Location"].unique()
    location_groups = [
        merged_data[merged_data["Location"] == loc]["Transaction_Revenue"]
        for loc in locations
    ]
    f_stat_loc, p_value_loc = stats.f_oneway(*location_groups)
    print(f"F-Statistic: {f_stat_loc:.4f}, P-Value: {p_value_loc:.4f}")
    if p_value_loc < 0.05:
        print(
            "Conclusion: Significant differences in purchase behavior across locations."
        )
    else:
        print(
            "Conclusion: No significant differences in purchase behavior across locations."
        )

    # Analyze purchase behavior across delivery charge tiers
    print("\nAnalysis by Delivery Charge Tiers:")
    print(
        "Null Hypothesis (H0): There is no significant difference in Transaction_Revenue across delivery charge tiers."
    )
    print(
        "Alternative Hypothesis (H1): At least one delivery charge tier has a significantly different Transaction_Revenue."
    )
    delivery_tiers = merged_data["Delivery_Charges"].unique()
    delivery_groups = [
        merged_data[merged_data["Delivery_Charges"] == tier]["Transaction_Revenue"]
        for tier in delivery_tiers
    ]
    f_stat_del, p_value_del = stats.f_oneway(*delivery_groups)
    print(f"F-Statistic: {f_stat_del:.4f}, P-Value: {p_value_del:.4f}")
    if p_value_del < 0.05:
        print(
            "Conclusion: Significant differences in purchase behavior across delivery charge tiers."
        )
    else:
        print(
            "Conclusion: No significant differences in purchase behavior across delivery charge tiers."
        )

    # Why One-Way ANOVA?
    print("\nWhy One-Way ANOVA?")
    print(
        "One-Way ANOVA is chosen because it allows us to compare the means of Transaction_Revenue across multiple groups (e.g., locations or delivery charge tiers) to determine if there are significant differences. It is appropriate when the dependent variable is continuous and the independent variable has two or more categorical groups."
    )

    # Return results as a dictionary
    return {
        "location_analysis": {
            "f_statistic": f_stat_loc,
            "p_value": p_value_loc,
            "significant": p_value_loc < 0.05,
        },
        "delivery_charge_analysis": {
            "f_statistic": f_stat_del,
            "p_value": p_value_del,
            "significant": p_value_del < 0.05,
        },
    }


if __name__ == "__main__":
    analysis_results = question_15()
