import scipy.stats as stats

from analysis import load_and_merge_data


def question_16():
    """
    Analyze the relationship between customer tenure and purchase frequency.

    Returns:
    --------
    dict: Results of the statistical test.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 16: RELATIONSHIP BETWEEN CUSTOMER TENURE AND PURCHASE FREQUENCY")
    print("=" * 100 + "\n")

    # Null and Alternative Hypotheses
    print(
        "Null Hypothesis (H0): There is no significant relationship between customer tenure and purchase frequency."
    )
    print(
        "Alternative Hypothesis (H1): There is a significant relationship between customer tenure and purchase frequency."
    )

    # Group customers by tenure and calculate purchase frequency
    tenure_groups = merged_data["Tenure_Months"].unique()
    tenure_groups.sort()

    # Filter out tenure groups with fewer than 2 transactions
    filtered_tenure_data = [
        merged_data[merged_data["Tenure_Months"] == tenure]["Transaction_ID"]
        for tenure in tenure_groups
        if merged_data[merged_data["Tenure_Months"] == tenure]["Transaction_ID"].count()
        > 1
    ]

    if len(filtered_tenure_data) < 2:
        print("Not enough data for One-Way ANOVA after filtering small samples.")
        return {"f_statistic": None, "p_value": None, "significant": False}

    # Perform One-Way ANOVA
    f_stat, p_value = stats.f_oneway(*filtered_tenure_data)
    print(f"F-Statistic: {f_stat:.4f}, P-Value: {p_value:.4f}")

    # Conclusion
    if p_value < 0.05:
        print(
            "Conclusion: Significant relationship between customer tenure and purchase frequency."
        )
    else:
        print(
            "Conclusion: No significant relationship between customer tenure and purchase frequency."
        )

    # Why One-Way ANOVA?
    print("\nWhy One-Way ANOVA?")
    print(
        "One-Way ANOVA is chosen because it allows us to compare the means of purchase frequency across multiple tenure groups to determine if there are significant differences."
    )

    # Return results as a dictionary
    return {"f_statistic": f_stat, "p_value": p_value, "significant": p_value < 0.05}


if __name__ == "__main__":
    analysis_results = question_16()
