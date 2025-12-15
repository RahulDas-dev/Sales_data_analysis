import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from analysis import load_and_merge_data


def question_12():
    """
    Group customers by their month of first purchase and analyze retention rates over time.

    Returns:
    --------
    pd.DataFrame: Cohort analysis with retention rates.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 12: COHORT ANALYSIS AND RETENTION RATES")
    print("=" * 100 + "\n")

    # Create a 'CohortMonth' column based on the first purchase month
    merged_data["CohortMonth"] = (
        merged_data.groupby("CustomerID")["Transaction_Date"]
        .transform("min")
        .dt.to_period("M")
    )

    # Create a 'TransactionMonth' column
    merged_data["TransactionMonth"] = merged_data["Transaction_Date"].dt.to_period("M")

    # Calculate the Cohort Index
    merged_data["CohortIndex"] = (
        merged_data["TransactionMonth"] - merged_data["CohortMonth"]
    ).apply(lambda x: x.n) + 1

    # Group by CohortMonth and CohortIndex to calculate retention
    cohort_data = (
        merged_data.groupby(["CohortMonth", "CohortIndex"])
        .agg({"CustomerID": pd.Series.nunique})
        .rename(columns={"CustomerID": "CustomerCount"})
        .reset_index()
    )

    # Pivot the data to create a retention matrix
    cohort_pivot = cohort_data.pivot(
        index="CohortMonth", columns="CohortIndex", values="CustomerCount"
    )

    # Calculate retention rates
    cohort_size = cohort_pivot.iloc[:, 0]
    retention_matrix = cohort_pivot.divide(cohort_size, axis=0)

    print("\nRetention Matrix:")
    print(retention_matrix)

    # Visualization: Retention Rates Heatmap
    plt.figure(figsize=(12, 8))
    sns.heatmap(
        retention_matrix,
        annot=True,
        fmt=".0%",
        cmap="Oranges",
        cbar_kws={"label": "Retention Rate"},
    )
    plt.title("Cohort Analysis - Retention Rates", fontsize=14, fontweight="bold")
    plt.xlabel("Cohort Index", fontweight="bold")
    plt.ylabel("Cohort Month", fontweight="bold")
    plt.tight_layout()
    plt.savefig("plots/q12_cohort_retention.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: plots/q12_cohort_retention.png")
    plt.show()

    # Strategic Recommendations
    print("\nStrategic Recommendations:")
    print(
        "- Focus on improving retention rates for early cohorts with targeted campaigns."
    )
    print("- Identify and replicate strategies used in high-retention cohorts.")
    print(
        "- Address drop-offs in retention by analyzing customer feedback and behavior."
    )

    return retention_matrix


if __name__ == "__main__":
    retention_rates = question_12()
