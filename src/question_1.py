"""
Question 1: Identify the months with the highest and lowest acquisition count
=============================================================================
What strategies could be implemented to address the fluctuations and ensure
consistent growth throughout the year?
"""

import sys
from pathlib import Path
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
from analysis import load_and_merge_data


def question_1():
    """
    Find highest and lowest acquisition months and recommend strategies
    """
    print("\n" + "=" * 80)
    print("QUESTION 1: HIGHEST AND LOWEST ACQUISITION MONTHS")
    print("=" * 80)

    merged_data = load_and_merge_data()

    # Get first purchase date for each customer
    first_purchase = (
        merged_data.groupby("CustomerID")["Transaction_Date"].min().reset_index()
    )
    first_purchase.columns = ["CustomerID", "First_Purchase_Date"]

    # Extract month from first purchase date
    first_purchase["Month"] = first_purchase["First_Purchase_Date"].dt.to_period("M")

    # Count acquisitions per month
    acquisition_counts = first_purchase["Month"].value_counts().sort_index()

    # Find highest and lowest acquisition months
    highest_month = acquisition_counts.idxmax()
    lowest_month = acquisition_counts.idxmin()
    highest_count = acquisition_counts.max()
    lowest_count = acquisition_counts.min()

    print("\n🎯 FINDINGS:")
    print(
        f"   Highest Acquisition Month: {highest_month} with {highest_count} new customers"
    )
    print(
        f"   Lowest Acquisition Month: {lowest_month} with {lowest_count} new customers"
    )

    print("\n📊 Monthly Acquisition Counts:")
    print(acquisition_counts.sort_index())

    # High value acquisitions (above 75th percentile)
    percentile_75 = acquisition_counts.quantile(0.75)
    high_value_months = acquisition_counts[acquisition_counts > percentile_75]

    print(f"\n🔥 HIGH VALUE ACQUISITIONS (> 75th Percentile: {percentile_75:.0f}):")
    for month, count in high_value_months.sort_values(ascending=False).items():
        pct_above = ((count - percentile_75) / percentile_75) * 100
        print(
            f"   {month}: {count} customers (+{pct_above:.1f}% above 75th percentile)"
        )

    # Visualize
    fig, ax = plt.subplots(figsize=(12, 5))

    # Color code: high value (>75th percentile) vs normal
    colors = [
        "darkgreen" if count > percentile_75 else "steelblue"
        for count in acquisition_counts.values
    ]

    acquisition_counts.sort_index().plot(
        kind="bar", ax=ax, color=colors, edgecolor="black", alpha=0.7
    )
    ax.axhline(
        y=percentile_75,
        color="red",
        linestyle="--",
        label="75th Percentile",
        linewidth=2,
    )
    ax.set_title(
        "Monthly Customer Acquisition (High Value > 75th Percentile)",
        fontsize=14,
        fontweight="bold",
    )
    ax.set_ylabel("New Customers", fontsize=12)
    ax.set_xlabel("Month", fontsize=12)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q1_acquisition_counts.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Strategies
    print("\n💡 STRATEGIES TO ADDRESS FLUCTUATIONS:")
    strategies = [
        "1. Run special promotions and loyalty rewards during low-acquisition months",
        "2. Use content marketing to maintain engagement during slower periods",
        "3. Avoid over-discounting in peak months; spread promotions evenly",
        "4. Analyze marketing spend correlation with acquisition trends",
        "5. Implement seasonal campaigns during high-acquisition periods",
        "6. Analyze competitor activities during low-performing months",
    ]
    for strategy in strategies:
        print(f"   {strategy}")

    return acquisition_counts


if __name__ == "__main__":
    question_1()
