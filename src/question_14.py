import scipy.stats as stats

from analysis import load_and_merge_data


def question_14():
    """
    Analyze if customers who use coupons have a different average transaction value compared to those who do not.

    Returns:
    --------
    dict: Results of the statistical test.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 14: COUPON USAGE AND TRANSACTION VALUE ANALYSIS")
    print("=" * 100 + "\n")

    # Separate data into two groups: 'Used' and 'Not Used' coupons
    with_coupons = merged_data[merged_data["Coupon_Status"] == "Used"][
        "Transaction_Revenue"
    ]
    without_coupons = merged_data[merged_data["Coupon_Status"] == "Not Used"][
        "Transaction_Revenue"
    ]

    # Perform an independent t-test
    t_stat, p_value = stats.ttest_ind(with_coupons, without_coupons, equal_var=False)

    print("\nStatistical Test Results:")
    print(f"T-Statistic: {t_stat:.4f}")
    print(f"P-Value: {p_value:.4f}")

    # Interpret the results
    if p_value < 0.05:
        print(
            "\nConclusion: There is a significant difference in average transaction value between customers who use coupons and those who do not."
        )
    else:
        print(
            "\nConclusion: There is no significant difference in average transaction value between customers who use coupons and those who do not."
        )

    # Return results as a dictionary
    return {"t_statistic": t_stat, "p_value": p_value, "significant": p_value < 0.05}


if __name__ == "__main__":
    test_results = question_14()
