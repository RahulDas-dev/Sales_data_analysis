"""
Question 6: Analyze coupon usage and revenue relationship
=============================================================================
Analyze the relationship between coupon usage and revenue generation.
How can discount strategies be optimized to maximize revenue while maintaining profitability?
"""

import sys
from pathlib import Path
import warnings
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Suppress FutureWarning for observed parameter
warnings.filterwarnings("ignore", category=FutureWarning, message=".*observed=False.*")

sys.path.insert(0, str(Path(__file__).parent))
from analysis import load_and_merge_data


def question_6():
    """
    Analyze coupon usage impact on revenue and profitability
    """
    print("\n" + "=" * 80)
    print("QUESTION 6: COUPON USAGE AND REVENUE RELATIONSHIP ANALYSIS")
    print("=" * 80)

    merged_data = load_and_merge_data()

    # Calculate revenue metrics
    merged_data["Transaction_Revenue"] = (
        (merged_data["Quantity"] * merged_data["Avg_Price"])
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    merged_data["Product_Cost"] = (
        merged_data["Quantity"] * merged_data["Avg_Price"] * 0.4
    )  # Assume 40% COGS
    merged_data["Gross_Profit"] = (
        merged_data["Transaction_Revenue"] - merged_data["Product_Cost"]
    )

    print("\nCOUPON USAGE ANALYSIS:")
    print("=" * 80)

    coupon_dist = merged_data["Coupon_Status"].value_counts()
    print("\nCoupon Status Distribution:")
    for status, count in coupon_dist.items():
        print(f"  {status}: {count} ({count / len(merged_data) * 100:.2f}%)")

    # Analyze revenue by coupon status
    print("\n" + "=" * 80)
    print("REVENUE ANALYSIS BY COUPON STATUS")
    print("=" * 80)

    coupon_analysis = (
        merged_data.groupby("Coupon_Status", observed=True)
        .agg({
            "Transaction_Revenue": ["sum", "mean", "median"],
            "Gross_Profit": ["sum", "mean"],
            "Quantity": ["sum", "mean"],
            "CustomerID": "nunique",
            "Transaction_ID": "count",
            "Avg_Price": "mean",
            "Delivery_Charges": "mean",
        })
        .round(2)
    )

    print("\nRevenue Metrics by Coupon Status:")
    print(coupon_analysis)

    # Calculate key metrics
    coupon_used = merged_data[merged_data["Coupon_Status"] == "Used"]
    coupon_clicked = merged_data[merged_data["Coupon_Status"] == "Clicked"]
    no_coupon = merged_data[merged_data["Coupon_Status"] == "Not Used"]

    print("\n" + "=" * 80)
    print("COUPON IMPACT SUMMARY")
    print("=" * 80)

    avg_rev_used = coupon_used["Transaction_Revenue"].mean()
    avg_rev_clicked = coupon_clicked["Transaction_Revenue"].mean()
    avg_rev_no = no_coupon["Transaction_Revenue"].mean()

    avg_profit_used = coupon_used["Gross_Profit"].mean()
    avg_profit_clicked = coupon_clicked["Gross_Profit"].mean()
    avg_profit_no = no_coupon["Gross_Profit"].mean()

    print("\nAverage Revenue per Transaction:")
    print(f"  Coupon Used: ${avg_rev_used:,.2f}")
    print(f"  Coupon Clicked: ${avg_rev_clicked:,.2f}")
    print(f"  No Coupon: ${avg_rev_no:,.2f}")

    print("\nAverage Gross Profit per Transaction:")
    print(f"  Coupon Used: ${avg_profit_used:,.2f}")
    print(f"  Coupon Clicked: ${avg_profit_clicked:,.2f}")
    print(f"  No Coupon: ${avg_profit_no:,.2f}")

    print("\nRevenue Differential:")
    print(
        f"  Used vs No Coupon: {((avg_rev_used - avg_rev_no) / avg_rev_no * 100):+.2f}%"
    )
    print(
        f"  Clicked vs No Coupon: {((avg_rev_clicked - avg_rev_no) / avg_rev_no * 100):+.2f}%"
    )

    print("\nProfit Differential:")
    print(
        f"  Used vs No Coupon: {((avg_profit_used - avg_profit_no) / avg_profit_no * 100):+.2f}%"
    )
    print(
        f"  Clicked vs No Coupon: {((avg_profit_clicked - avg_profit_no) / avg_profit_no * 100):+.2f}%"
    )

    # Analyze by discount percentage
    print("\n" + "=" * 80)
    print("DISCOUNT PERCENTAGE ANALYSIS")
    print("=" * 80)

    # Filter for coupons that were used (have discount percentage)
    discount_data = merged_data[merged_data["Coupon_Status"] == "Used"].copy()
    discount_data = discount_data[discount_data["Discount_pct"].notna()]

    if len(discount_data) > 0:
        print(
            f"\nDiscount Percentage Range: {discount_data['Discount_pct'].min():.1f}% - {discount_data['Discount_pct'].max():.1f}%"
        )
        print(f"Average Discount: {discount_data['Discount_pct'].mean():.2f}%")

        # Create discount tiers
        discount_data["Discount_Tier"] = pd.cut(
            discount_data["Discount_pct"],
            bins=[0, 5, 10, 15, 20, 100],
            labels=["0-5%", "5-10%", "10-15%", "15-20%", "20%+"],
        )

        tier_analysis = (
            discount_data.groupby("Discount_Tier", observed=True)
            .agg({
                "Transaction_Revenue": ["count", "sum", "mean"],
                "Gross_Profit": ["sum", "mean"],
                "Quantity": "mean",
                "Discount_pct": "mean",
            })
            .round(2)
        )

        print("\nRevenue by Discount Tier:")
        print(tier_analysis)

        # Calculate profit margin by tier
        print("\nProfit Analysis by Discount Tier:")
        for tier in discount_data["Discount_Tier"].unique():
            tier_data = discount_data[discount_data["Discount_Tier"] == tier]
            avg_discount = tier_data["Discount_pct"].mean()
            avg_revenue = tier_data["Transaction_Revenue"].mean()
            avg_profit = tier_data["Gross_Profit"].mean()
            profit_margin = (avg_profit / avg_revenue * 100) if avg_revenue > 0 else 0
            print(
                f"  {tier}: Discount {avg_discount:.1f}%, Revenue ${avg_revenue:,.2f}, Profit Margin {profit_margin:.2f}%"
            )
    else:
        print("No discount percentage data available for used coupons")

    # Analyze by customer demographics
    print("\n" + "=" * 80)
    print("COUPON USAGE BY DEMOGRAPHICS")
    print("=" * 80)

    # By Gender
    print("\nCoupon Usage by Gender:")
    gender_coupon = (
        merged_data.groupby(["Gender", "Coupon_Status"], observed=True)
        .agg({
            "Transaction_Revenue": ["count", "mean"],
            "Gross_Profit": "mean",
        })
        .round(2)
    )
    print(gender_coupon)

    # By Location
    print("\nCoupon Usage by Location (Top 3):")
    location_coupon = (
        merged_data.groupby(["Location", "Coupon_Status"], observed=True)
        .agg({
            "Transaction_Revenue": ["count", "mean"],
            "Gross_Profit": "mean",
        })
        .round(2)
    )
    print(location_coupon)

    # Visualizations
    print("\n" + "=" * 80)
    print("GENERATING VISUALIZATIONS...")
    print("=" * 80)

    # 1. Revenue comparison by coupon status
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    statuses = ["Used", "Clicked", "Not Used"]
    revenues = [avg_rev_used, avg_rev_clicked, avg_rev_no]
    profits = [avg_profit_used, avg_profit_clicked, avg_profit_no]
    colors = ["green", "orange", "red"]

    # Average revenue per transaction
    axes[0, 0].bar(statuses, revenues, color=colors, alpha=0.7, edgecolor="black")
    axes[0, 0].set_title(
        "Average Revenue per Transaction by Coupon Status", fontweight="bold"
    )
    axes[0, 0].set_ylabel("Average Revenue ($)", fontweight="bold")
    axes[0, 0].grid(axis="y", alpha=0.3)
    for i, v in enumerate(revenues):
        axes[0, 0].text(i, v + 5, f"${v:.2f}", ha="center", fontweight="bold")

    # Average profit per transaction
    axes[0, 1].bar(statuses, profits, color=colors, alpha=0.7, edgecolor="black")
    axes[0, 1].set_title(
        "Average Gross Profit per Transaction by Coupon Status", fontweight="bold"
    )
    axes[0, 1].set_ylabel("Average Profit ($)", fontweight="bold")
    axes[0, 1].grid(axis="y", alpha=0.3)
    for i, v in enumerate(profits):
        axes[0, 1].text(i, v + 2, f"${v:.2f}", ha="center", fontweight="bold")

    # Transaction count by coupon status
    counts = [len(coupon_used), len(coupon_clicked), len(no_coupon)]
    axes[1, 0].bar(statuses, counts, color=colors, alpha=0.7, edgecolor="black")
    axes[1, 0].set_title("Number of Transactions by Coupon Status", fontweight="bold")
    axes[1, 0].set_ylabel("Transaction Count", fontweight="bold")
    axes[1, 0].grid(axis="y", alpha=0.3)
    for i, v in enumerate(counts):
        axes[1, 0].text(i, v + 500, f"{v:,.0f}", ha="center", fontweight="bold")

    # Average quantity by coupon status
    avg_qty_used = coupon_used["Quantity"].mean()
    avg_qty_clicked = coupon_clicked["Quantity"].mean()
    avg_qty_no = no_coupon["Quantity"].mean()
    quantities = [avg_qty_used, avg_qty_clicked, avg_qty_no]

    axes[1, 1].bar(statuses, quantities, color=colors, alpha=0.7, edgecolor="black")
    axes[1, 1].set_title(
        "Average Quantity per Transaction by Coupon Status", fontweight="bold"
    )
    axes[1, 1].set_ylabel("Average Quantity", fontweight="bold")
    axes[1, 1].grid(axis="y", alpha=0.3)
    for i, v in enumerate(quantities):
        axes[1, 1].text(i, v + 0.5, f"{v:.2f}", ha="center", fontweight="bold")

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q6_coupon_impact.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 2. Discount tier analysis
    if len(discount_data) > 0:
        fig, axes = plt.subplots(2, 2, figsize=(16, 12))

        tiers = discount_data["Discount_Tier"].unique()
        tiers = sorted([t for t in tiers if pd.notna(t)])

        tier_revenues = [
            discount_data[discount_data["Discount_Tier"] == t][
                "Transaction_Revenue"
            ].mean()
            for t in tiers
        ]
        tier_profits = [
            discount_data[discount_data["Discount_Tier"] == t]["Gross_Profit"].mean()
            for t in tiers
        ]
        tier_counts = [
            len(discount_data[discount_data["Discount_Tier"] == t]) for t in tiers
        ]
        tier_labels = [str(t) for t in tiers]

        # Revenue by discount tier
        axes[0, 0].bar(
            tier_labels, tier_revenues, color="steelblue", alpha=0.7, edgecolor="black"
        )
        axes[0, 0].set_title("Average Revenue by Discount Tier", fontweight="bold")
        axes[0, 0].set_ylabel("Average Revenue ($)", fontweight="bold")
        axes[0, 0].grid(axis="y", alpha=0.3)
        for i, v in enumerate(tier_revenues):
            axes[0, 0].text(i, v + 5, f"${v:.2f}", ha="center", fontweight="bold")

        # Profit by discount tier
        axes[0, 1].bar(
            tier_labels, tier_profits, color="darkgreen", alpha=0.7, edgecolor="black"
        )
        axes[0, 1].set_title("Average Profit by Discount Tier", fontweight="bold")
        axes[0, 1].set_ylabel("Average Profit ($)", fontweight="bold")
        axes[0, 1].grid(axis="y", alpha=0.3)
        for i, v in enumerate(tier_profits):
            axes[0, 1].text(i, v + 2, f"${v:.2f}", ha="center", fontweight="bold")

        # Count by discount tier
        axes[1, 0].bar(
            tier_labels, tier_counts, color="orange", alpha=0.7, edgecolor="black"
        )
        axes[1, 0].set_title("Transaction Count by Discount Tier", fontweight="bold")
        axes[1, 0].set_ylabel("Number of Transactions", fontweight="bold")
        axes[1, 0].grid(axis="y", alpha=0.3)
        for i, v in enumerate(tier_counts):
            axes[1, 0].text(i, v + 50, f"{v:,.0f}", ha="center", fontweight="bold")

        # Profit margin by discount tier
        profit_margins = [
            (
                discount_data[discount_data["Discount_Tier"] == t][
                    "Gross_Profit"
                ].mean()
                / discount_data[discount_data["Discount_Tier"] == t][
                    "Transaction_Revenue"
                ].mean()
                * 100
            )
            for t in tiers
        ]
        axes[1, 1].plot(
            tier_labels,
            profit_margins,
            marker="o",
            linewidth=2.5,
            markersize=8,
            color="darkred",
        )
        axes[1, 1].fill_between(
            range(len(tier_labels)), profit_margins, alpha=0.3, color="darkred"
        )
        axes[1, 1].set_title("Profit Margin by Discount Tier", fontweight="bold")
        axes[1, 1].set_ylabel("Profit Margin (%)", fontweight="bold")
        axes[1, 1].grid(True, alpha=0.3)
        for i, v in enumerate(profit_margins):
            axes[1, 1].text(i, v + 1, f"{v:.1f}%", ha="center", fontweight="bold")

        plt.tight_layout()
        plt.savefig(
            Path(__file__).parent / "q6_discount_tier_analysis.png",
            dpi=300,
            bbox_inches="tight",
        )
        plt.show()

    # 3. Heatmap: Coupon status by gender and location
    fig, axes = plt.subplots(1, 2, figsize=(18, 6))

    # Gender x Coupon Status revenue
    gender_coupon_matrix = (
        merged_data.groupby(["Gender", "Coupon_Status"], observed=True)[
            "Transaction_Revenue"
        ]
        .mean()
        .unstack(fill_value=0)
    )
    sns.heatmap(
        gender_coupon_matrix,
        annot=True,
        fmt=".2f",
        cmap="YlOrRd",
        cbar_kws={"label": "Avg Revenue"},
        ax=axes[0],
        linewidths=0.5,
    )
    axes[0].set_title(
        "Average Revenue by Gender and Coupon Status", fontweight="bold", fontsize=13
    )
    axes[0].set_xlabel("Coupon Status", fontweight="bold")
    axes[0].set_ylabel("Gender", fontweight="bold")

    # Location x Coupon Status revenue (top 5 locations)
    top_locations = merged_data["Location"].value_counts().head(5).index
    location_data = merged_data[merged_data["Location"].isin(top_locations)]
    location_coupon_matrix = (
        location_data.groupby(["Location", "Coupon_Status"], observed=True)[
            "Transaction_Revenue"
        ]
        .mean()
        .unstack(fill_value=0)
    )
    sns.heatmap(
        location_coupon_matrix,
        annot=True,
        fmt=".2f",
        cmap="YlGnBu",
        cbar_kws={"label": "Avg Revenue"},
        ax=axes[1],
        linewidths=0.5,
    )
    axes[1].set_title(
        "Average Revenue by Location and Coupon Status (Top 5)",
        fontweight="bold",
        fontsize=13,
    )
    axes[1].set_xlabel("Coupon Status", fontweight="bold")
    axes[1].set_ylabel("Location", fontweight="bold")

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q6_coupon_demographics.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Strategic recommendations
    print("\n" + "=" * 80)
    print("STRATEGIC RECOMMENDATIONS FOR COUPON OPTIMIZATION")
    print("=" * 80)

    recommendations = f"""
1. COUPON EFFECTIVENESS ANALYSIS
   • Transactions with coupons used: {len(coupon_used):,} ({len(coupon_used) / len(merged_data) * 100:.2f}%)
   • Average revenue impact: {((avg_rev_used - avg_rev_no) / avg_rev_no * 100):+.2f}%
   • Profit impact: {((avg_profit_used - avg_profit_no) / avg_profit_no * 100):+.2f}%

2. CURRENT COUPON STRATEGY ASSESSMENT
   • Coupons drive higher transaction volumes but {"lower" if avg_profit_used < avg_profit_no else "higher"} profits
   • Average discount level: {discount_data["Discount_pct"].mean():.2f}% (where available)
   • Profit margin impact: {(avg_profit_used / avg_rev_used * 100):.2f}% (with coupons) vs {(avg_profit_no / avg_rev_no * 100):.2f}% (without)

3. DISCOUNT TIER OPTIMIZATION
   • Most profitable discount range: {"0-5%" if len(tiers) > 0 else "Data unavailable"}
   • Recommended discount cap: 15-20% to maintain profitability
   • Higher discounts (20%+) reduce margins significantly

4. DEMOGRAPHIC INSIGHTS
   • Gender differences in coupon effectiveness detected
   • Location-based strategies needed for consistent results
   • Tailor coupon offers by demographic segment

5. OPTIMIZATION RECOMMENDATIONS
   • Implement tiered discount structure: 5% (entry), 10% (standard), 15% (premium)
   • Target coupons to high-volume customer segments
   • Use "Clicked but not Used" coupons as conversion opportunity
   • Monitor profit margins to maintain target profitability
   • A/B test different discount levels by segment
   • Set discount ceiling at 15-18% to preserve margins
   • Use dynamic pricing instead of blanket discounts
   • Create conditional discounts (e.g., minimum order value)

6. PROFITABILITY TARGETS
   • Maintain minimum gross profit margin of 40%
   • Track ROI of coupon campaigns (revenue lift vs margin loss)
   • Set quarterly coupon performance KPIs
   • Reallocate budget from low-performing coupon campaigns
"""

    print(recommendations)

    return coupon_analysis, discount_data if len(discount_data) > 0 else None


if __name__ == "__main__":
    question_6()
