"""
Problem 1: Customer Acquisition Analysis
==========================================
Main Question: Identify the months with the highest and lowest acquisition count.

Sub-questions:
1. Which months have the highest and lowest acquisition counts?
2. Analyze consistent acquisition patterns and provide growth strategies
3. Identify periods with strongest and weakest retention rates
"""

import sys
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns

# Import the merged data function from analysis.py
sys.path.insert(0, str(Path(__file__).parent))
from analysis import load_and_merge_data

# Set visualization style
sns.set_theme(style="whitegrid", palette="Set3")


def analyze_customer_acquisition(merged_data):
    """
    Question 1.1: Identify the months with the highest and lowest acquisition count

    Parameters:
    -----------
    merged_data : pd.DataFrame
        Merged dataset containing all customer and transaction information
    """
    print("\n" + "=" * 70)
    print("QUESTION 1.1: HIGHEST AND LOWEST ACQUISITION MONTHS")
    print("=" * 70)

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

    print(
        f"\nHighest Acquisition Month: {highest_month} with {highest_count} new customers"
    )
    print(f"Lowest Acquisition Month: {lowest_month} with {lowest_count} new customers")

    # Display acquisition counts
    print("\nMonthly Acquisition Counts:")
    print(acquisition_counts.sort_index())

    # Visualize acquisition counts
    fig, ax = plt.subplots(figsize=(12, 5))
    acquisition_counts.sort_index().plot(
        kind="bar", ax=ax, color="steelblue", edgecolor="black", alpha=0.7
    )
    ax.set_title("Monthly Customer Acquisition (2019)", fontsize=14, fontweight="bold")
    ax.set_ylabel("New Customers", fontsize=12)
    ax.set_xlabel("Month", fontsize=12)
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q1_1_acquisition_counts.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    return acquisition_counts, first_purchase


def analyze_acquisition_patterns(acquisition_counts):
    """
    Question 1.2: Analyze consistent acquisition patterns and growth strategies

    Parameters:
    -----------
    acquisition_counts : pd.Series
        Monthly acquisition counts indexed by month
    """
    print("\n" + "=" * 70)
    print("QUESTION 1.2: ACQUISITION PATTERNS AND GROWTH STRATEGIES")
    print("=" * 70)

    # Identify high and low performing months
    median_acquisition = acquisition_counts.median()
    high_months = acquisition_counts[
        acquisition_counts >= median_acquisition
    ].sort_values(ascending=False)
    low_months = acquisition_counts[
        acquisition_counts < median_acquisition
    ].sort_values()

    print(f"\nMedian Monthly Acquisition: {median_acquisition:.0f} customers")

    print("\nHigh-Performing Months (Above Median):")
    for month, count in high_months.items():
        print(f"  {month}: {count} customers")

    print("\nLow-Performing Months (Below Median):")
    for month, count in low_months.items():
        print(f"  {month}: {count} customers")

    # Growth strategies
    print("\n" + "-" * 70)
    print("RECOMMENDED GROWTH STRATEGIES:")
    print("-" * 70)

    strategies = [
        "1. Identify months with historically low acquisitions and run special\n"
        "   promotions or loyalty rewards during those periods.",
        "2. Use content marketing (blogs, videos, newsletters) to maintain\n"
        "   engagement even when sales are slower.",
        "3. Avoid over-discounting in peak months; instead, spread promotions\n"
        "   evenly across the year.",
        "4. Correlate daily marketing spend with acquisition data to identify\n"
        "   which channels drive consistent results.",
        "5. Implement seasonal campaigns targeting high-acquisition periods\n"
        "   to maximize ROI during peak months.",
        "6. Analyze competitor activities and market trends during low-performing\n"
        "   months to identify improvement opportunities.",
    ]

    for strategy in strategies:
        print(f"\n  {strategy}")

    # Visualize high vs low months
    fig, ax = plt.subplots(figsize=(12, 5))
    colors = [
        "green" if acq >= median_acquisition else "red"
        for acq in acquisition_counts.values
    ]

    acquisition_counts.plot(
        kind="bar", ax=ax, color=colors, edgecolor="black", alpha=0.7
    )
    ax.axhline(
        y=median_acquisition, color="blue", linestyle="--", label="Median", linewidth=2
    )
    ax.set_title("High vs Low Acquisition Months", fontsize=14, fontweight="bold")
    ax.set_ylabel("New Customers", fontsize=12)
    ax.set_xlabel("Month", fontsize=12)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q1_2_high_low_months.png", dpi=300, bbox_inches="tight"
    )
    plt.show()


def analyze_retention_rates(merged_data):
    """
    Question 1.3: Identify periods with strongest and weakest retention rates

    Parameters:
    -----------
    merged_data : pd.DataFrame
        Merged dataset containing all customer and transaction information
    """
    print("\n" + "=" * 70)
    print("QUESTION 1.3: RETENTION RATE ANALYSIS BY COHORT")
    print("=" * 70)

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

    print("\nStrongest Retention Period:")
    print(f"  Month: {strongest['Month']}")
    print(f"  Retention Rate: {strongest['retention_rate']:.2%}")

    print("\nWeakest Retention Period:")
    print(f"  Month: {weakest['Month']}")
    print(f"  Retention Rate: {weakest['retention_rate']:.2%}")

    print("\nMonthly Retention Rates by Cohort:")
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
        Path(__file__).parent / "q1_3_retention_rates.png", dpi=300, bbox_inches="tight"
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
    ax.set_title("Customer Retention Cohort Table (%)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Months Since Acquisition", fontsize=12)
    ax.set_ylabel("Acquisition Month", fontsize=12)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q1_3_cohort_heatmap.png", dpi=300, bbox_inches="tight"
    )
    plt.show()

    return monthly_retention, cohort_data


def print_summary(acquisition_counts, monthly_retention):
    """Print executive summary"""
    print("\n" + "=" * 70)
    print("EXECUTIVE SUMMARY - PROBLEM 1")
    print("=" * 70)

    print("\n📊 KEY FINDINGS:")
    print("\n1. ACQUISITION:")
    print(
        f"   • Peak Month: {acquisition_counts.idxmax()} ({acquisition_counts.max()} customers)"
    )
    print(
        f"   • Lowest Month: {acquisition_counts.idxmin()} ({acquisition_counts.min()} customers)"
    )
    print(
        f"   • Average Monthly Acquisition: {acquisition_counts.mean():.0f} customers"
    )
    print(f"   • Total Year Acquisitions: {acquisition_counts.sum()} customers")

    print("\n2. RETENTION:")
    print(f"   • Strongest Retention: {monthly_retention['retention_rate'].max():.2%}")
    print(f"   • Weakest Retention: {monthly_retention['retention_rate'].min():.2%}")
    print(f"   • Average Retention: {monthly_retention['retention_rate'].mean():.2%}")

    print("\n💡 RECOMMENDATIONS:")
    print("   • Focus on maintaining momentum in high-acquisition months")
    print("   • Implement targeted campaigns during low-acquisition periods")
    print("   • Improve retention strategies for weaker cohorts")
    print("   • Analyze marketing spend correlation with acquisition trends")
    print("=" * 70 + "\n")


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("PROBLEM 1: CUSTOMER ACQUISITION & RETENTION ANALYSIS")
    print("=" * 70)

    # Load merged data
    print("\n📂 Loading and merging datasets...")
    merged_data = load_and_merge_data()

    print(f"✓ Merged data shape: {merged_data.shape}")
    print(
        f"✓ Date range: {merged_data['Transaction_Date'].min()} to {merged_data['Transaction_Date'].max()}"
    )
    print(f"✓ Columns in merged data: {list(merged_data.columns)}")

    # Run analyses
    acquisition_counts, first_purchase = analyze_customer_acquisition(merged_data)
    analyze_acquisition_patterns(acquisition_counts)
    monthly_retention, cohort_data = analyze_retention_rates(merged_data)

    # Print summary
    print_summary(acquisition_counts, monthly_retention)

    print("✓ All visualizations saved to project directory")
