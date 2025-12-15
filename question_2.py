"""
Question 2: Analyze consistent monthly acquisition patterns
=============================================================================
Determine if certain months consistently show higher or lower acquisitions.
How can the company capitalize on high-performing months and improve
performance during slower periods?

Includes:
- High vs Low performing months analysis
- Acquisition patterns by demographics (Gender, Location, Tenure)
- Revenue & economic metrics by acquisition month
"""

import sys
from pathlib import Path
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).parent))
from analysis import load_and_merge_data


def analyze_acquisition_by_demographics(merged_data):
    """
    Analyze acquisition patterns by Customer Demographics
    (Gender, Location, Tenure)
    """
    print("\n" + "=" * 80)
    print("DEMOGRAPHIC ANALYSIS: ACQUISITION BY GENDER, LOCATION & TENURE")
    print("=" * 80)

    # Get first purchase info with demographics
    first_purchase_demo = (
        merged_data.groupby("CustomerID")
        .agg({
            "Transaction_Date": "min",
            "Gender": "first",
            "Location": "first",
            "Tenure_Months": "first",
        })
        .reset_index()
    )

    first_purchase_demo.columns = [
        "CustomerID",
        "First_Purchase_Date",
        "Gender",
        "Location",
        "Tenure_Months",
    ]
    first_purchase_demo["Month"] = first_purchase_demo[
        "First_Purchase_Date"
    ].dt.to_period("M")

    # Analysis by Gender
    print("\n📊 ACQUISITION BY GENDER:")
    gender_acq = first_purchase_demo.groupby("Gender").size()
    print(gender_acq)

    gender_by_month = (
        first_purchase_demo.groupby(["Month", "Gender"]).size().unstack(fill_value=0)
    )
    print("\nGender distribution by acquisition month:")
    print(gender_by_month)

    # Visualize by Gender
    fig, ax = plt.subplots(figsize=(12, 5))
    gender_by_month.plot(
        kind="bar", ax=ax, color=["#FF69B4", "#4169E1"], alpha=0.7, edgecolor="black"
    )
    ax.set_title("Customer Acquisition by Gender", fontsize=14, fontweight="bold")
    ax.set_ylabel("Number of New Customers", fontsize=12)
    ax.set_xlabel("Acquisition Month", fontsize=12)
    ax.legend(title="Gender")
    ax.grid(axis="y", alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q2_acquisition_by_gender.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Analysis by Location
    print("\n📊 ACQUISITION BY LOCATION:")
    location_acq = (
        first_purchase_demo.groupby("Location").size().sort_values(ascending=False)
    )
    print(location_acq)

    fig, ax = plt.subplots(figsize=(12, 5))
    location_acq.plot(kind="barh", ax=ax, color="coral", edgecolor="black", alpha=0.7)
    ax.set_title("Customer Acquisition by Location", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of New Customers", fontsize=12)
    ax.grid(axis="x", alpha=0.3)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q2_acquisition_by_location.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Analysis by Tenure at Acquisition
    print("\n📊 TENURE AT FIRST PURCHASE:")
    print(f"Average Tenure: {first_purchase_demo['Tenure_Months'].mean():.1f} months")
    print(f"Median Tenure: {first_purchase_demo['Tenure_Months'].median():.1f} months")
    print(f"Min Tenure: {first_purchase_demo['Tenure_Months'].min()} months")
    print(f"Max Tenure: {first_purchase_demo['Tenure_Months'].max()} months")

    # Tenure distribution
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.hist(
        first_purchase_demo["Tenure_Months"],
        bins=30,
        color="teal",
        edgecolor="black",
        alpha=0.7,
    )
    ax.set_title(
        "Distribution of Customer Tenure at First Purchase",
        fontsize=14,
        fontweight="bold",
    )
    ax.set_xlabel("Tenure (Months)", fontsize=12)
    ax.set_ylabel("Number of Customers", fontsize=12)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q2_tenure_distribution.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    return first_purchase_demo


def analyze_acquisition_revenue_metrics(merged_data):
    """
    Analyze Revenue & Economic Metrics by Acquisition Month
    (Price, Charges, GST, Discount impact)
    """
    print("\n" + "=" * 80)
    print("REVENUE ANALYSIS: ECONOMIC METRICS BY ACQUISITION MONTH")
    print("=" * 80)

    # Get first purchase month for each customer
    first_purchase_by_customer = (
        merged_data.groupby("CustomerID")["Transaction_Date"].min().reset_index()
    )
    first_purchase_by_customer.columns = ["CustomerID", "First_Purchase_Date"]
    first_purchase_by_customer["First_Month"] = first_purchase_by_customer[
        "First_Purchase_Date"
    ].dt.to_period("M")

    # Merge back to get all transactions with first purchase month
    data_with_acq_month = merged_data.merge(
        first_purchase_by_customer[["CustomerID", "First_Month"]], on="CustomerID"
    )

    # Filter for first purchase transactions
    first_purchase_transactions = data_with_acq_month[
        data_with_acq_month["Transaction_Date"]
        == data_with_acq_month["First_Purchase_Date"]
    ]

    # Calculate metrics by acquisition month
    acq_month_metrics = (
        first_purchase_transactions.groupby("First_Month")
        .agg({
            "Avg_Price": ["mean", "sum"],
            "Quantity": ["mean", "sum"],
            "Delivery_Charges": "mean",
            "GST": "mean",
            "Discount_pct": "mean",
            "CustomerID": "count",
        })
        .round(2)
    )

    acq_month_metrics.columns = [
        "Avg_Price_Mean",
        "Total_Revenue",
        "Avg_Quantity_Mean",
        "Total_Quantity",
        "Avg_Delivery_Charges",
        "Avg_GST",
        "Avg_Discount_pct",
        "New_Customers",
    ]

    print("\n📊 Revenue Metrics by Acquisition Month:")
    print(acq_month_metrics)

    # Calculate Revenue per Customer by Acquisition Month
    acq_month_metrics["Revenue_per_Customer"] = (
        acq_month_metrics["Total_Revenue"] / acq_month_metrics["New_Customers"]
    ).round(2)

    print("\nRevenue Per New Customer by Month:")
    print(acq_month_metrics[["Revenue_per_Customer", "New_Customers"]])

    # Visualize Revenue Metrics
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Revenue per customer
    acq_month_metrics["Revenue_per_Customer"].plot(
        kind="bar", ax=axes[0, 0], color="darkgreen", alpha=0.7, edgecolor="black"
    )
    axes[0, 0].set_title(
        "Revenue per New Customer by Acquisition Month", fontweight="bold"
    )
    axes[0, 0].set_ylabel("Revenue ($)", fontsize=11)
    axes[0, 0].grid(axis="y", alpha=0.3)
    axes[0, 0].tick_params(axis="x", rotation=45)

    # Average Discount by Month
    acq_month_metrics["Avg_Discount_pct"].plot(
        kind="bar", ax=axes[0, 1], color="orange", alpha=0.7, edgecolor="black"
    )
    axes[0, 1].set_title("Average Discount % by Acquisition Month", fontweight="bold")
    axes[0, 1].set_ylabel("Discount %", fontsize=11)
    axes[0, 1].grid(axis="y", alpha=0.3)
    axes[0, 1].tick_params(axis="x", rotation=45)

    # Average Quantity
    acq_month_metrics["Avg_Quantity_Mean"].plot(
        kind="bar", ax=axes[1, 0], color="steelblue", alpha=0.7, edgecolor="black"
    )
    axes[1, 0].set_title(
        "Average Quantity per Customer by Acquisition Month", fontweight="bold"
    )
    axes[1, 0].set_ylabel("Quantity", fontsize=11)
    axes[1, 0].grid(axis="y", alpha=0.3)
    axes[1, 0].tick_params(axis="x", rotation=45)

    # Average GST (Tax)
    acq_month_metrics["Avg_GST"].plot(
        kind="bar", ax=axes[1, 1], color="crimson", alpha=0.7, edgecolor="black"
    )
    axes[1, 1].set_title("Average GST (Tax) by Acquisition Month", fontweight="bold")
    axes[1, 1].set_ylabel("GST Amount ($)", fontsize=11)
    axes[1, 1].grid(axis="y", alpha=0.3)
    axes[1, 1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q2_revenue_metrics.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    return acq_month_metrics


def question_2():
    """
    Analyze acquisition patterns: high vs low performing months,
    demographics, and revenue metrics
    """
    print("\n" + "=" * 80)
    print("QUESTION 2: ACQUISITION PATTERN ANALYSIS")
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

    # Identify high and low performing months
    median_acquisition = acquisition_counts.median()
    high_months = acquisition_counts[
        acquisition_counts >= median_acquisition
    ].sort_values(ascending=False)
    low_months = acquisition_counts[
        acquisition_counts < median_acquisition
    ].sort_values()

    print(f"\n📈 MEDIAN MONTHLY ACQUISITION: {median_acquisition:.0f} customers")

    print("\n🔺 HIGH-PERFORMING MONTHS (Above Median):")
    for month, count in high_months.items():
        pct = ((count - median_acquisition) / median_acquisition) * 100
        print(f"   {month}: {count} customers (+{pct:.1f}% vs median)")

    print("\n🔻 LOW-PERFORMING MONTHS (Below Median):")
    for month, count in low_months.items():
        pct = ((median_acquisition - count) / median_acquisition) * 100
        print(f"   {month}: {count} customers (-{pct:.1f}% vs median)")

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
        Path(__file__).parent / "q2_high_low_months.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Strategies for high performers
    print("\n💡 STRATEGIES FOR HIGH-PERFORMING MONTHS:")
    high_strategies = [
        "1. Increase marketing budget during these months to maximize ROI",
        "2. Prepare inventory for higher demand",
        "3. Bundle products to increase average transaction value",
        "4. Use these months for launching new products",
        "5. Analyze what worked and replicate for other months",
    ]
    for strategy in high_strategies:
        print(f"   {strategy}")

    print("\n💡 STRATEGIES FOR LOW-PERFORMING MONTHS:")
    low_strategies = [
        "1. Launch aggressive promotional campaigns",
        "2. Offer time-limited discounts or flash sales",
        "3. Use email/SMS marketing to re-engage past customers",
        "4. Create seasonal or holiday-specific offers",
        "5. Implement referral programs for faster acquisition",
    ]
    for strategy in low_strategies:
        print(f"   {strategy}")

    # Run demographic and revenue analyses
    first_purchase_demo = analyze_acquisition_by_demographics(merged_data)
    acq_month_metrics = analyze_acquisition_revenue_metrics(merged_data)

    return (
        acquisition_counts,
        median_acquisition,
        first_purchase_demo,
        acq_month_metrics,
    )


if __name__ == "__main__":
    question_2()
