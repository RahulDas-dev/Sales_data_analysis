"""
Question 3: Identify retention rate periods and strategies
=============================================================================
Identify periods with the strongest and weakest retention rates.
What strategies could be implemented to improve retention during weaker months?
"""

import sys
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

sys.path.insert(0, str(Path(__file__).parent))
from analysis import load_and_merge_data


def question_3():
    """
    Analyze retention rates by customer acquisition cohort
    """
    print("\n" + "=" * 80)
    print("QUESTION 3: RETENTION RATE ANALYSIS BY COHORT")
    print("=" * 80)

    merged_data = load_and_merge_data()

    # Create copy for cohort analysis
    cohort_df = merged_data.copy()
    cohort_df["period"] = cohort_df["Transaction_Date"].dt.to_period("M")
    cohort_df["first_period"] = (
        cohort_df.groupby("CustomerID")["Transaction_Date"]
        .transform("min")
        .dt.to_period("M")
    )

    # Calculate cohort index (months since first purchase)
    cohort_df["cohort_index"] = (cohort_df["period"] - cohort_df["first_period"]).apply(
        lambda x: x.n
    )

    # Create cohort data
    cohort_data = (
        cohort_df.groupby(["first_period", "cohort_index"])["CustomerID"]
        .nunique()
        .reset_index()
        .rename(columns={"CustomerID": "Customer_Count"})
    )

    # Get cohort sizes (customers acquired in first month)
    cohort_sizes = cohort_data[cohort_data["cohort_index"] == 0].set_index(
        "first_period"
    )["Customer_Count"]

    # Calculate retention rate
    cohort_data["cohort_size"] = cohort_data["first_period"].map(cohort_sizes)
    cohort_data["retention_rate"] = (
        cohort_data["Customer_Count"] / cohort_data["cohort_size"]
    )

    # Filter for retention only (exclude acquisition month)
    retention_only = cohort_data[cohort_data["cohort_index"] > 0]

    # Calculate monthly retention by cohort month
    monthly_retention = (
        retention_only.groupby("first_period")["retention_rate"]
        .mean()
        .reset_index()
        .rename(columns={"first_period": "Month"})
    )

    monthly_retention = monthly_retention.sort_values("Month")

    # Find strongest and weakest retention
    strongest = monthly_retention.loc[monthly_retention["retention_rate"].idxmax()]
    weakest = monthly_retention.loc[monthly_retention["retention_rate"].idxmin()]

    print("\n🔝 STRONGEST RETENTION PERIOD:")
    print(f"   Month: {strongest['Month']}")
    print(f"   Retention Rate: {strongest['retention_rate']:.2%}")

    print("\n🔻 WEAKEST RETENTION PERIOD:")
    print(f"   Month: {weakest['Month']}")
    print(f"   Retention Rate: {weakest['retention_rate']:.2%}")

    print("\n📊 Monthly Retention Rates by Cohort:")
    print(monthly_retention.to_string(index=False))

    # Visualize retention rates
    fig, ax = plt.subplots(figsize=(12, 5))
    months_str = monthly_retention["Month"].astype(str)
    ax.plot(
        months_str,
        monthly_retention["retention_rate"] * 100,
        marker="o",
        linewidth=2,
        markersize=8,
        color="steelblue",
    )
    ax.set_title(
        "Monthly Customer Retention Rate by Cohort", fontsize=14, fontweight="bold"
    )
    ax.set_xlabel("Acquisition Month", fontsize=12)
    ax.set_ylabel("Retention Rate (%)", fontsize=12)
    ax.grid(True, alpha=0.3)
    ax.set_ylim([0, 100])
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q3_retention_rates.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

    # Create cohort table (heatmap)
    cohort_pivot = cohort_data[cohort_data["cohort_index"] >= 0].pivot_table(
        index="first_period", columns="cohort_index", values="retention_rate"
    )

    fig, ax = plt.subplots(figsize=(14, 8))
    sns.heatmap(
        cohort_pivot * 100,
        annot=True,
        fmt=".1f",
        cmap="RdYlGn",
        cbar_kws={"label": "Retention Rate (%)"},
        ax=ax,
        vmin=0,
        vmax=100,
    )
    ax.set_title(
        "Customer Retention Cohort Heatmap (%)", fontsize=14, fontweight="bold"
    )
    ax.set_xlabel("Months Since Acquisition", fontsize=12)
    ax.set_ylabel("Acquisition Month", fontsize=12)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q3_cohort_heatmap.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

    # Strategies to improve weak retention
    print("\n💡 STRATEGIES TO IMPROVE RETENTION:")
    strategies = [
        "1. Implement personalized email/SMS campaigns in the first 90 days",
        "2. Create loyalty programs with early incentives",
        "3. Provide exceptional customer service during critical first months",
        "4. Offer product recommendations based on first purchase",
        "5. Send re-engagement campaigns to at-risk customers",
        "6. Analyze why strong cohorts retain better and replicate",
        "7. Create milestone-based rewards (30-day, 60-day, 90-day)",
        "8. Implement feedback loops to address pain points early",
    ]
    for strategy in strategies:
        print(f"   {strategy}")

    return monthly_retention, cohort_data


if __name__ == "__main__":
    question_3()
