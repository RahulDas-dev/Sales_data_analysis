import matplotlib.pyplot as plt
import seaborn as sns
from analysis import load_and_merge_data


def question_20():
    """
    Analyze daily sales trends to identify high-performing and low-performing days.

    Returns:
    --------
    dict: Insights on daily sales trends.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 20: DAILY SALES TRENDS - HIGH AND LOW PERFORMING DAYS")
    print("=" * 100 + "\n")

    # Calculate Total_Revenue
    merged_data["Total_Revenue"] = (
        (merged_data["Quantity"] * merged_data["Avg_Price"])
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    # Extract day of week from Transaction_Date
    merged_data["DayOfWeek"] = merged_data["Transaction_Date"].dt.day_name()
    merged_data["DayOfWeekNum"] = merged_data["Transaction_Date"].dt.dayofweek

    # Group by day of week to calculate total revenue and transaction count
    daily_sales = (
        merged_data.groupby(["DayOfWeek", "DayOfWeekNum"])
        .agg({
            "Total_Revenue": "sum",
            "Transaction_ID": "count",
            "Quantity": "sum",
        })
        .reset_index()
    )

    # Sort by day of week number (Monday=0, Sunday=6)
    daily_sales = daily_sales.sort_values("DayOfWeekNum")

    # Calculate average revenue per transaction
    daily_sales["Avg_Revenue_Per_Transaction"] = (
        daily_sales["Total_Revenue"] / daily_sales["Transaction_ID"]
    )

    # Rename columns for clarity
    daily_sales = daily_sales.rename(
        columns={
            "Transaction_ID": "Transaction_Count",
            "Quantity": "Total_Quantity",
        }
    )

    # Display daily sales summary
    print("\nDaily Sales Summary:")
    print("=" * 100)
    print(
        daily_sales[
            [
                "DayOfWeek",
                "Total_Revenue",
                "Transaction_Count",
                "Total_Quantity",
                "Avg_Revenue_Per_Transaction",
            ]
        ]
    )
    print("\n")

    # Identify high and low performing days
    high_performing_day = daily_sales.loc[daily_sales["Total_Revenue"].idxmax()]
    low_performing_day = daily_sales.loc[daily_sales["Total_Revenue"].idxmin()]

    print(f"\nHigh-Performing Day: {high_performing_day['DayOfWeek']}")
    print(f"  - Total Revenue: ${high_performing_day['Total_Revenue']:,.2f}")
    print(f"  - Transaction Count: {high_performing_day['Transaction_Count']:,}")
    print(
        f"  - Average Revenue per Transaction: ${high_performing_day['Avg_Revenue_Per_Transaction']:,.2f}"
    )

    print(f"\nLow-Performing Day: {low_performing_day['DayOfWeek']}")
    print(f"  - Total Revenue: ${low_performing_day['Total_Revenue']:,.2f}")
    print(f"  - Transaction Count: {low_performing_day['Transaction_Count']:,}")
    print(
        f"  - Average Revenue per Transaction: ${low_performing_day['Avg_Revenue_Per_Transaction']:,.2f}"
    )

    # Calculate performance metrics
    revenue_diff = (
        high_performing_day["Total_Revenue"] - low_performing_day["Total_Revenue"]
    )
    revenue_diff_pct = (revenue_diff / low_performing_day["Total_Revenue"]) * 100

    print("\nPerformance Gap:")
    print(f"  - Revenue Difference: ${revenue_diff:,.2f} ({revenue_diff_pct:.2f}%)")
    print("\n")

    # Create visualizations
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    # Plot 1: Total Revenue by Day of Week
    sns.barplot(
        data=daily_sales,
        x="DayOfWeek",
        y="Total_Revenue",
        hue="DayOfWeek",
        palette="viridis",
        legend=False,
        ax=axes[0, 0],
    )
    axes[0, 0].set_title("Total Revenue by Day of Week", fontsize=14, fontweight="bold")
    axes[0, 0].set_xlabel("Day of Week")
    axes[0, 0].set_ylabel("Total Revenue ($)")
    axes[0, 0].tick_params(axis="x", rotation=45)

    # Add value labels on bars
    for container in axes[0, 0].containers:
        axes[0, 0].bar_label(container, fmt="%.0f", padding=3)

    # Plot 2: Transaction Count by Day of Week
    sns.barplot(
        data=daily_sales,
        x="DayOfWeek",
        y="Transaction_Count",
        hue="DayOfWeek",
        palette="coolwarm",
        legend=False,
        ax=axes[0, 1],
    )
    axes[0, 1].set_title(
        "Transaction Count by Day of Week", fontsize=14, fontweight="bold"
    )
    axes[0, 1].set_xlabel("Day of Week")
    axes[0, 1].set_ylabel("Transaction Count")
    axes[0, 1].tick_params(axis="x", rotation=45)

    # Add value labels on bars
    for container in axes[0, 1].containers:
        axes[0, 1].bar_label(container, fmt="%.0f", padding=3)

    # Plot 3: Average Revenue per Transaction by Day of Week
    sns.barplot(
        data=daily_sales,
        x="DayOfWeek",
        y="Avg_Revenue_Per_Transaction",
        hue="DayOfWeek",
        palette="mako",
        legend=False,
        ax=axes[1, 0],
    )
    axes[1, 0].set_title(
        "Average Revenue per Transaction by Day of Week", fontsize=14, fontweight="bold"
    )
    axes[1, 0].set_xlabel("Day of Week")
    axes[1, 0].set_ylabel("Average Revenue per Transaction ($)")
    axes[1, 0].tick_params(axis="x", rotation=45)

    # Add value labels on bars
    for container in axes[1, 0].containers:
        axes[1, 0].bar_label(container, fmt="%.2f", padding=3)

    # Plot 4: Total Quantity Sold by Day of Week
    sns.barplot(
        data=daily_sales,
        x="DayOfWeek",
        y="Total_Quantity",
        hue="DayOfWeek",
        palette="rocket",
        legend=False,
        ax=axes[1, 1],
    )
    axes[1, 1].set_title(
        "Total Quantity Sold by Day of Week", fontsize=14, fontweight="bold"
    )
    axes[1, 1].set_xlabel("Day of Week")
    axes[1, 1].set_ylabel("Total Quantity")
    axes[1, 1].tick_params(axis="x", rotation=45)

    # Add value labels on bars
    for container in axes[1, 1].containers:
        axes[1, 1].bar_label(container, fmt="%.0f", padding=3)

    plt.tight_layout()
    plt.show()

    # Strategic recommendations
    print("\n" + "=" * 100)
    print("STRATEGIC RECOMMENDATIONS TO BOOST SALES ON SLOWER DAYS")
    print("=" * 100 + "\n")

    print("1. PROMOTIONAL STRATEGIES:")
    print(
        f"   - Offer special discounts or flash sales on {low_performing_day['DayOfWeek']}s"
    )
    print("   - Create 'Day-of-the-Week' exclusive deals to drive traffic")
    print("   - Launch limited-time offers to create urgency")

    print("\n2. MARKETING INITIATIVES:")
    print(f"   - Increase marketing spend on {low_performing_day['DayOfWeek']}s")
    print("   - Send targeted email campaigns on slower days")
    print("   - Leverage social media to promote special day-specific offers")

    print("\n3. CUSTOMER ENGAGEMENT:")
    print("   - Introduce loyalty program bonus points on low-performing days")
    print("   - Create bundle deals to increase average transaction value")
    print("   - Offer free delivery or reduced delivery charges on slower days")

    print("\n4. OPERATIONAL OPTIMIZATION:")
    print(
        f"   - Analyze why {high_performing_day['DayOfWeek']}s perform better and replicate those factors"
    )
    print("   - Consider staffing adjustments based on daily patterns")
    print("   - Optimize inventory availability for high-demand days")

    print("\n")

    # Return insights
    return {
        "daily_sales": daily_sales,
        "high_performing_day": high_performing_day.to_dict(),
        "low_performing_day": low_performing_day.to_dict(),
        "performance_gap": {
            "revenue_difference": revenue_diff,
            "percentage_difference": revenue_diff_pct,
        },
    }


if __name__ == "__main__":
    analysis_results = question_20()
    print("\nAnalysis completed successfully!")
