import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")

from analysis import load_and_merge_data

"""
Question 8: Marketing Spend vs Revenue ROI Analysis
=====================================================
Analyze the relationship between monthly marketing spend and revenue.
Identify months with disproportionately high/low ROI and provide strategy recommendations.
"""


def question_8():
    """
    Analyze marketing spend vs revenue ROI relationship.

    Returns:
    --------
    tuple: (monthly_metrics, roi_analysis)
    """

    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 8: MARKETING SPEND VS REVENUE ROI ANALYSIS")
    print("=" * 100 + "\n")

    # Load Marketing Spend data
    dataset_dir = Path(
        "C:/Users/rdas6/OneDrive/Desktop/codespace/scaler/Business_case_study_1/datasets"
    )
    marketing_spend = pd.read_csv(dataset_dir / "Marketing_Spend.csv")
    marketing_spend["Date"] = pd.to_datetime(marketing_spend["Date"])
    marketing_spend["Month"] = marketing_spend["Date"].dt.to_period("M")

    print("STEP 1: Calculate Monthly Revenue from Transactions")
    print("-" * 100)

    # Calculate revenue per transaction
    merged_data["Transaction_Revenue"] = (
        merged_data["Quantity"] * merged_data["Avg_Price"]
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    # Group by month to get total revenue
    monthly_revenue = (
        merged_data.groupby("Month")
        .agg({
            "Transaction_Revenue": "sum",
            "Transaction_ID": "count",
            "CustomerID": "nunique",
        })
        .reset_index()
    )

    monthly_revenue.columns = [
        "Month",
        "Total_Revenue",
        "Num_Transactions",
        "Unique_Customers",
    ]

    print("\nMonthly Revenue Summary:")
    print(f"  - Total months: {len(monthly_revenue)}")
    print(
        f"  - Revenue range: ${monthly_revenue['Total_Revenue'].min():,.2f} - ${monthly_revenue['Total_Revenue'].max():,.2f}"
    )
    print(
        f"  - Average monthly revenue: ${monthly_revenue['Total_Revenue'].mean():,.2f}"
    )

    # Calculate monthly marketing spend
    print("\nSTEP 2: Calculate Monthly Marketing Spend")
    print("-" * 100)

    monthly_marketing = (
        marketing_spend.groupby("Month")
        .agg({"Offline_Spend": "sum", "Online_Spend": "sum"})
        .reset_index()
    )

    monthly_marketing["Total_Spend"] = (
        monthly_marketing["Offline_Spend"] + monthly_marketing["Online_Spend"]
    )
    monthly_marketing["Online_Pct"] = (
        monthly_marketing["Online_Spend"] / monthly_marketing["Total_Spend"] * 100
    )

    print("\nMonthly Marketing Spend Summary:")
    print(f"  - Total months: {len(monthly_marketing)}")
    print(
        f"  - Total spend range: ${monthly_marketing['Total_Spend'].min():,.2f} - ${monthly_marketing['Total_Spend'].max():,.2f}"
    )
    print(f"  - Average monthly spend: ${monthly_marketing['Total_Spend'].mean():,.2f}")
    print(
        f"  - Online vs Offline avg: {monthly_marketing['Online_Pct'].mean():.1f}% online"
    )

    # Merge revenue and marketing spend
    print("\nSTEP 3: Calculate ROI Metrics")
    print("-" * 100)

    monthly_metrics = pd.merge(
        monthly_revenue, monthly_marketing, on="Month", how="inner"
    )

    # Calculate ROI metrics
    monthly_metrics["ROI_Ratio"] = (
        monthly_metrics["Total_Revenue"] / monthly_metrics["Total_Spend"]
    )
    monthly_metrics["ROAS"] = (
        monthly_metrics["Total_Revenue"] / monthly_metrics["Total_Spend"]
    )  # Return on Ad Spend
    monthly_metrics["Cost_Per_Transaction"] = (
        monthly_metrics["Total_Spend"] / monthly_metrics["Num_Transactions"]
    )
    monthly_metrics["Cost_Per_Customer"] = (
        monthly_metrics["Total_Spend"] / monthly_metrics["Unique_Customers"]
    )
    monthly_metrics["Revenue_Per_Customer"] = (
        monthly_metrics["Total_Revenue"] / monthly_metrics["Unique_Customers"]
    )
    monthly_metrics["Revenue_Per_Transaction"] = (
        monthly_metrics["Total_Revenue"] / monthly_metrics["Num_Transactions"]
    )

    # Calculate Spend Efficiency
    monthly_metrics["Spend_Efficiency"] = (
        monthly_metrics["Revenue_Per_Transaction"]
        / monthly_metrics["Cost_Per_Transaction"]
    )

    print("\nROI Metrics Calculated:")
    print(
        f"  - ROI (Revenue/Spend) range: {monthly_metrics['ROI_Ratio'].min():.2f}x - {monthly_metrics['ROI_Ratio'].max():.2f}x"
    )
    print(f"  - Average ROI: {monthly_metrics['ROI_Ratio'].mean():.2f}x")
    print(
        f"  - Cost per transaction range: ${monthly_metrics['Cost_Per_Transaction'].min():.2f} - ${monthly_metrics['Cost_Per_Transaction'].max():.2f}"
    )

    # Identify outliers and efficiency categories
    print("\nSTEP 4: Identify ROI Outliers")
    print("-" * 100)

    roi_mean = monthly_metrics["ROI_Ratio"].mean()
    roi_std = monthly_metrics["ROI_Ratio"].std()

    monthly_metrics["ROI_Category"] = "Normal"
    monthly_metrics.loc[
        monthly_metrics["ROI_Ratio"] > roi_mean + roi_std, "ROI_Category"
    ] = "High ROI"
    monthly_metrics.loc[
        monthly_metrics["ROI_Ratio"] < roi_mean - roi_std, "ROI_Category"
    ] = "Low ROI"

    high_roi = monthly_metrics[monthly_metrics["ROI_Category"] == "High ROI"]
    low_roi = monthly_metrics[monthly_metrics["ROI_Category"] == "Low ROI"]

    print(f"\nHigh ROI Months (ROI > {roi_mean + roi_std:.2f}x):")
    if len(high_roi) > 0:
        for idx, row in high_roi.iterrows():
            print(
                f"  - {row['Month']}: ROI {row['ROI_Ratio']:.2f}x | Spend ${row['Total_Spend']:,.0f} | Revenue ${row['Total_Revenue']:,.0f}"
            )
    else:
        print("  - None")

    print(f"\nLow ROI Months (ROI < {roi_mean - roi_std:.2f}x):")
    if len(low_roi) > 0:
        for idx, row in low_roi.iterrows():
            print(
                f"  - {row['Month']}: ROI {row['ROI_Ratio']:.2f}x | Spend ${row['Total_Spend']:,.0f} | Revenue ${row['Total_Revenue']:,.0f}"
            )
    else:
        print("  - None")

    # Channel efficiency analysis
    print("\nSTEP 5: Channel Efficiency Analysis (Online vs Offline)")
    print("-" * 100)

    avg_online_pct = monthly_marketing["Online_Pct"].mean()
    avg_offline_pct = 100 - avg_online_pct

    print("\nChannel Mix:")
    print(f"  - Online spend: {avg_online_pct:.1f}%")
    print(f"  - Offline spend: {avg_offline_pct:.1f}%")

    # Correlation analysis
    print("\nSTEP 6: Correlation Analysis")
    print("-" * 100)

    correlation_metrics = monthly_metrics[
        [
            "Total_Spend",
            "Total_Revenue",
            "Num_Transactions",
            "Unique_Customers",
            "Online_Spend",
            "Offline_Spend",
        ]
    ].corr()

    print(
        f"\nSpend vs Revenue Correlation: {correlation_metrics.loc['Total_Spend', 'Total_Revenue']:.3f}"
    )
    print(
        f"Online Spend vs Revenue Correlation: {correlation_metrics.loc['Online_Spend', 'Total_Revenue']:.3f}"
    )
    print(
        f"Offline Spend vs Revenue Correlation: {correlation_metrics.loc['Offline_Spend', 'Total_Revenue']:.3f}"
    )

    # ROI Analysis Summary
    roi_analysis = {
        "avg_roi": monthly_metrics["ROI_Ratio"].mean(),
        "best_month": monthly_metrics.loc[monthly_metrics["ROI_Ratio"].idxmax()],
        "worst_month": monthly_metrics.loc[monthly_metrics["ROI_Ratio"].idxmin()],
        "high_roi_months": high_roi,
        "low_roi_months": low_roi,
        "correlation": correlation_metrics.loc["Total_Spend", "Total_Revenue"],
    }

    # Visualization 1: Monthly Revenue vs Marketing Spend
    print("\nSTEP 7: Generating Visualizations")
    print("-" * 100)

    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle(
        "Marketing Spend vs Revenue Analysis", fontsize=16, fontweight="bold", y=0.995
    )

    # Plot 1: Revenue and Spend Trend
    ax1 = axes[0, 0]
    ax1_twin = ax1.twinx()

    months_str = monthly_metrics["Month"].astype(str)
    ax1.bar(
        months_str,
        monthly_metrics["Total_Revenue"] / 1000,
        alpha=0.7,
        color="steelblue",
        label="Revenue",
    )
    ax1_twin.plot(
        months_str,
        monthly_metrics["Total_Spend"] / 1000,
        color="red",
        marker="o",
        linewidth=2,
        label="Spend",
    )

    ax1.set_xlabel("Month", fontweight="bold")
    ax1.set_ylabel("Revenue ($K)", fontweight="bold", color="steelblue")
    ax1_twin.set_ylabel("Marketing Spend ($K)", fontweight="bold", color="red")
    ax1.set_title("Monthly Revenue vs Marketing Spend Trend", fontweight="bold")
    ax1.tick_params(axis="y", labelcolor="steelblue")
    ax1_twin.tick_params(axis="y", labelcolor="red")
    ax1.grid(alpha=0.3)
    ax1.tick_params(axis="x", rotation=45)

    # Plot 2: ROI by Month
    ax2 = axes[0, 1]
    colors = [
        "green" if x > roi_mean else "red" if x < roi_mean else "gray"
        for x in monthly_metrics["ROI_Ratio"]
    ]
    ax2.bar(months_str, monthly_metrics["ROI_Ratio"], color=colors, alpha=0.7)
    ax2.axhline(
        y=roi_mean,
        color="black",
        linestyle="--",
        linewidth=2,
        label=f"Avg ROI ({roi_mean:.2f}x)",
    )
    ax2.axhline(
        y=roi_mean + roi_std, color="darkgreen", linestyle=":", linewidth=2, alpha=0.5
    )
    ax2.axhline(
        y=roi_mean - roi_std, color="darkred", linestyle=":", linewidth=2, alpha=0.5
    )
    ax2.set_xlabel("Month", fontweight="bold")
    ax2.set_ylabel("ROI Ratio (Revenue/Spend)", fontweight="bold")
    ax2.set_title(
        "ROI by Month (Green=Above Average, Red=Below Average)", fontweight="bold"
    )
    ax2.legend()
    ax2.grid(alpha=0.3)
    ax2.tick_params(axis="x", rotation=45)

    # Plot 3: Cost Per Customer vs Revenue Per Customer
    ax3 = axes[1, 0]
    ax3.scatter(
        monthly_metrics["Cost_Per_Customer"],
        monthly_metrics["Revenue_Per_Customer"],
        s=100,
        alpha=0.6,
        c=monthly_metrics["ROI_Ratio"],
        cmap="RdYlGn",
        edgecolors="black",
    )
    ax3.set_xlabel("Cost Per Customer ($)", fontweight="bold")
    ax3.set_ylabel("Revenue Per Customer ($)", fontweight="bold")
    ax3.set_title("Spend Efficiency: Cost vs Revenue Per Customer", fontweight="bold")
    ax3.grid(alpha=0.3)

    # Add diagonal reference line (break-even)
    max_val = max(ax3.get_xlim()[1], ax3.get_ylim()[1])
    ax3.plot([0, max_val], [0, max_val], "k--", alpha=0.3, label="Break-even line")
    ax3.legend()

    # Plot 4: Online vs Offline Spend Correlation with Revenue
    ax4 = axes[1, 1]
    width = 0.35
    x_pos = np.arange(len(months_str))

    ax4.bar(
        x_pos - width / 2,
        monthly_metrics["Online_Spend"] / 1000,
        width,
        label="Online Spend",
        alpha=0.7,
        color="skyblue",
    )
    ax4.bar(
        x_pos + width / 2,
        monthly_metrics["Offline_Spend"] / 1000,
        width,
        label="Offline Spend",
        alpha=0.7,
        color="orange",
    )

    ax4.set_xlabel("Month", fontweight="bold")
    ax4.set_ylabel("Spend ($K)", fontweight="bold")
    ax4.set_title("Online vs Offline Marketing Spend", fontweight="bold")
    ax4.set_xticks(x_pos)
    ax4.set_xticklabels(months_str, rotation=45)
    ax4.legend()
    ax4.grid(alpha=0.3, axis="y")

    plt.tight_layout()
    plt.savefig("q8_marketing_roi_analysis.png", dpi=300, bbox_inches="tight")
    print("\n✓ Saved: q8_marketing_roi_analysis.png")
    plt.close()

    # Visualization 2: ROI Components and Efficiency
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    fig.suptitle(
        "ROI Components and Efficiency Metrics", fontsize=16, fontweight="bold", y=0.995
    )

    # Plot 1: Cost Per Transaction Trend
    ax1 = axes[0, 0]
    ax1.plot(
        months_str,
        monthly_metrics["Cost_Per_Transaction"],
        marker="o",
        linewidth=2,
        markersize=8,
        color="purple",
        alpha=0.7,
    )
    ax1.fill_between(
        range(len(months_str)),
        monthly_metrics["Cost_Per_Transaction"],
        alpha=0.3,
        color="purple",
    )
    ax1.set_xlabel("Month", fontweight="bold")
    ax1.set_ylabel("Cost Per Transaction ($)", fontweight="bold")
    ax1.set_title("Cost Per Transaction Trend", fontweight="bold")
    ax1.grid(alpha=0.3)
    ax1.tick_params(axis="x", rotation=45)

    # Plot 2: Revenue Per Transaction Trend
    ax2 = axes[0, 1]
    ax2.plot(
        months_str,
        monthly_metrics["Revenue_Per_Transaction"],
        marker="s",
        linewidth=2,
        markersize=8,
        color="green",
        alpha=0.7,
    )
    ax2.fill_between(
        range(len(months_str)),
        monthly_metrics["Revenue_Per_Transaction"],
        alpha=0.3,
        color="green",
    )
    ax2.set_xlabel("Month", fontweight="bold")
    ax2.set_ylabel("Revenue Per Transaction ($)", fontweight="bold")
    ax2.set_title("Revenue Per Transaction Trend", fontweight="bold")
    ax2.grid(alpha=0.3)
    ax2.tick_params(axis="x", rotation=45)

    # Plot 3: Spend Efficiency (Revenue/Cost per transaction)
    ax3 = axes[1, 0]
    colors_eff = [
        "green" if x > 1 else "red" for x in monthly_metrics["Spend_Efficiency"]
    ]
    ax3.bar(
        months_str, monthly_metrics["Spend_Efficiency"], color=colors_eff, alpha=0.7
    )
    ax3.axhline(
        y=1, color="black", linestyle="--", linewidth=2, label="Break-even (1.0x)"
    )
    ax3.set_xlabel("Month", fontweight="bold")
    ax3.set_ylabel("Spend Efficiency Ratio", fontweight="bold")
    ax3.set_title("Spend Efficiency (Revenue/Cost per Transaction)", fontweight="bold")
    ax3.legend()
    ax3.grid(alpha=0.3)
    ax3.tick_params(axis="x", rotation=45)

    # Plot 4: Spend vs Transaction Count
    ax4 = axes[1, 1]
    ax4_twin = ax4.twinx()

    ax4.bar(
        months_str,
        monthly_metrics["Total_Spend"] / 1000,
        alpha=0.6,
        color="coral",
        label="Spend",
    )
    ax4_twin.plot(
        months_str,
        monthly_metrics["Num_Transactions"],
        color="darkblue",
        marker="d",
        linewidth=2,
        markersize=8,
        label="Transactions",
    )

    ax4.set_xlabel("Month", fontweight="bold")
    ax4.set_ylabel("Marketing Spend ($K)", fontweight="bold", color="coral")
    ax4_twin.set_ylabel("Number of Transactions", fontweight="bold", color="darkblue")
    ax4.set_title("Marketing Spend vs Transaction Volume", fontweight="bold")
    ax4.tick_params(axis="y", labelcolor="coral")
    ax4_twin.tick_params(axis="y", labelcolor="darkblue")
    ax4.grid(alpha=0.3)
    ax4.tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.savefig("q8_roi_components.png", dpi=300, bbox_inches="tight")
    print("✓ Saved: q8_roi_components.png")
    plt.close()

    # Visualization 3: Heatmap of Metrics Correlation
    fig, ax = plt.subplots(figsize=(12, 8))

    heatmap_data = monthly_metrics[
        [
            "Total_Spend",
            "Total_Revenue",
            "Num_Transactions",
            "Unique_Customers",
            "Online_Spend",
            "Offline_Spend",
            "ROI_Ratio",
        ]
    ].corr()

    sns.heatmap(
        heatmap_data,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        center=0,
        square=True,
        cbar_kws={"label": "Correlation"},
        ax=ax,
        vmin=-1,
        vmax=1,
    )
    ax.set_title(
        "Correlation Matrix: Marketing Metrics vs Revenue",
        fontsize=14,
        fontweight="bold",
        pad=20,
    )

    plt.tight_layout()
    plt.savefig("q8_correlation_heatmap.png", dpi=300, bbox_inches="tight")
    print("✓ Saved: q8_correlation_heatmap.png")
    plt.close()

    # Key Insights and Recommendations
    print("\nSTEP 8: Strategic Recommendations")
    print("-" * 100)

    recommendations = """
KEY FINDINGS:

1. ROI PERFORMANCE:
   - Average ROI: {avg_roi:.2f}x (for every $1 spent, ${avg_roi:.2f} revenue generated)
   - Best Month: {best_month_label} with ROI of {best_roi:.2f}x
   - Worst Month: {worst_month_label} with ROI of {worst_roi:.2f}x
   - Variability: ROI ranges from {min_roi:.2f}x to {max_roi:.2f}x

2. OUTLIER MONTHS:
   - {high_count} month(s) with HIGH ROI (>1 std above mean)
   - {low_count} month(s) with LOW ROI (<1 std below mean)
   - {normal_count} month(s) with NORMAL ROI

3. SPEND EFFICIENCY:
   - Average Cost Per Customer: ${avg_cpc:.2f}
   - Average Revenue Per Customer: ${avg_rpc:.2f}
   - Customer Profit Margin: ${cust_margin:.2f} per customer
   - Efficiency Ratio: {eff_ratio:.2f}x (how much revenue generated per marketing dollar spent)

4. CHANNEL PERFORMANCE:
   - Online/Offline Mix: {online_pct:.1f}% online, {offline_pct:.1f}% offline
   - Online-Revenue Correlation: {online_corr:.3f}
   - Offline-Revenue Correlation: {offline_corr:.3f}
   - Stronger Channel: {stronger_channel}

STRATEGIC RECOMMENDATIONS:

A. FOR HIGH ROI MONTHS:
   - Replicate the marketing mix and messaging used
   - Increase budgets during these peak periods (higher ROI = more efficient spend)
   - Document product categories that performed well
   - Track customer acquisition cost (CAC) during these months
   
B. FOR LOW ROI MONTHS:
   - Conduct root cause analysis (seasonality, competition, external factors)
   - Test alternative marketing channels with smaller budgets
   - Consider shifting budget to proven high-ROI periods
   - Improve targeting to reduce wasted spend

C. CHANNEL OPTIMIZATION:
   - Evaluate if {stronger_channel} spend should be increased
   - Test reallocating {weaker_channel} budget to {stronger_channel}
   - Run A/B tests with 70/30 split before major reallocation
   - Monitor CAC and conversion rate by channel

D. COST MANAGEMENT:
   - Target Cost Per Customer: {cpc_target:.2f} (reduce from ${avg_cpc:.2f})
   - Focus on high-transaction months when marketing is more efficient
   - Implement bid optimization to reduce Cost Per Transaction
   - Track incremental revenue vs. baseline to measure true ROI

E. STRATEGIC INSIGHTS:
   - Strong correlation ({correlation:.3f}) indicates marketing spend drives revenue
   - Inconsistent ROI suggests optimization opportunities
   - Review external factors (seasonality, promotions, competition) for low-ROI months
   - Consider predictive modeling to forecast optimal spend levels
    """.format(
        avg_roi=roi_analysis["avg_roi"],
        best_month_label=str(roi_analysis["best_month"]["Month"]),
        best_roi=roi_analysis["best_month"]["ROI_Ratio"],
        worst_month_label=str(roi_analysis["worst_month"]["Month"]),
        worst_roi=roi_analysis["worst_month"]["ROI_Ratio"],
        min_roi=monthly_metrics["ROI_Ratio"].min(),
        max_roi=monthly_metrics["ROI_Ratio"].max(),
        high_count=len(high_roi),
        low_count=len(low_roi),
        normal_count=len(monthly_metrics[monthly_metrics["ROI_Category"] == "Normal"]),
        avg_cpc=monthly_metrics["Cost_Per_Customer"].mean(),
        avg_rpc=monthly_metrics["Revenue_Per_Customer"].mean(),
        cust_margin=monthly_metrics["Revenue_Per_Customer"].mean()
        - monthly_metrics["Cost_Per_Customer"].mean(),
        eff_ratio=monthly_metrics["Spend_Efficiency"].mean(),
        online_pct=avg_online_pct,
        offline_pct=avg_offline_pct,
        online_corr=correlation_metrics.loc["Online_Spend", "Total_Revenue"],
        offline_corr=correlation_metrics.loc["Offline_Spend", "Total_Revenue"],
        stronger_channel="Online"
        if correlation_metrics.loc["Online_Spend", "Total_Revenue"]
        > correlation_metrics.loc["Offline_Spend", "Total_Revenue"]
        else "Offline",
        weaker_channel="Offline"
        if correlation_metrics.loc["Online_Spend", "Total_Revenue"]
        > correlation_metrics.loc["Offline_Spend", "Total_Revenue"]
        else "Online",
        correlation=roi_analysis["correlation"],
        cpc_target=monthly_metrics["Cost_Per_Customer"].quantile(0.25),
    )

    print(recommendations)

    return monthly_metrics, roi_analysis


if __name__ == "__main__":
    monthly_metrics, roi_analysis = question_8()
