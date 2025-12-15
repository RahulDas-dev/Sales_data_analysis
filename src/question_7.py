"""
Question 7: Top-performing products analysis
=============================================================================
Identify the top-performing products and analyze the factors driving their success.
How can this insight inform inventory management and promotional strategies?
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


def question_7():
    """
    Analyze top-performing products and success factors
    """
    print("\n" + "=" * 80)
    print("QUESTION 7: TOP-PERFORMING PRODUCTS ANALYSIS")
    print("=" * 80)

    merged_data = load_and_merge_data()

    # Calculate product-level metrics
    merged_data["Transaction_Revenue"] = (
        (merged_data["Quantity"] * merged_data["Avg_Price"])
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    # Product performance analysis
    print("\nPRODUCT PERFORMANCE METRICS:")
    print("=" * 80)

    product_analysis = (
        merged_data.groupby("Product_Category", observed=True)
        .agg({
            "Transaction_Revenue": ["sum", "mean", "median"],
            "Quantity": ["sum", "mean"],
            "CustomerID": "nunique",
            "Transaction_ID": "count",
            "Avg_Price": "mean",
            "Delivery_Charges": "mean",
            "Coupon_Status": lambda x: (x == "Used").sum(),
        })
        .round(2)
    )

    product_analysis.columns = [
        "Total_Revenue",
        "Avg_Revenue",
        "Median_Revenue",
        "Total_Quantity",
        "Avg_Quantity",
        "Unique_Customers",
        "Num_Transactions",
        "Avg_Price",
        "Avg_Delivery_Charge",
        "Coupon_Count",
    ]

    product_analysis = product_analysis.sort_values("Total_Revenue", ascending=False)

    print("\nProduct Performance Summary (sorted by Total Revenue):")
    print(product_analysis)

    # Top 5 products
    top_5 = product_analysis.head(5)
    bottom_5 = product_analysis.tail(5)

    print("\n" + "=" * 80)
    print("TOP 5 PERFORMING PRODUCTS")
    print("=" * 80)
    for idx, (category, row) in enumerate(top_5.iterrows(), 1):
        print(f"\n{idx}. {category}")
        print(f"   Total Revenue: ${row['Total_Revenue']:,.2f}")
        print(f"   Avg Revenue per Transaction: ${row['Avg_Revenue']:,.2f}")
        print(f"   Total Quantity Sold: {row['Total_Quantity']:,.0f} units")
        print(f"   Avg Price: ${row['Avg_Price']:,.2f}")
        print(f"   Number of Transactions: {row['Num_Transactions']:,.0f}")
        print(f"   Unique Customers: {row['Unique_Customers']:,.0f}")
        print(f"   Coupon Usage Count: {row['Coupon_Count']:,.0f}")

    print("\n" + "=" * 80)
    print("BOTTOM 5 PERFORMING PRODUCTS")
    print("=" * 80)
    for idx, (category, row) in enumerate(bottom_5.iterrows(), 1):
        print(f"\n{idx}. {category}")
        print(f"   Total Revenue: ${row['Total_Revenue']:,.2f}")
        print(f"   Avg Revenue per Transaction: ${row['Avg_Revenue']:,.2f}")
        print(f"   Total Quantity Sold: {row['Total_Quantity']:,.0f} units")
        print(f"   Avg Price: ${row['Avg_Price']:,.2f}")
        print(f"   Number of Transactions: {row['Num_Transactions']:,.0f}")
        print(f"   Unique Customers: {row['Unique_Customers']:,.0f}")

    # Analyze success factors
    print("\n" + "=" * 80)
    print("SUCCESS FACTORS ANALYSIS")
    print("=" * 80)

    # Calculate correlation with success
    analysis_metrics = pd.DataFrame({
        "Category": product_analysis.index,
        "Revenue": product_analysis["Total_Revenue"].values,
        "Avg_Price": product_analysis["Avg_Price"].values,
        "Quantity": product_analysis["Total_Quantity"].values,
        "Num_Transactions": product_analysis["Num_Transactions"].values,
        "Unique_Customers": product_analysis["Unique_Customers"].values,
        "Coupon_Usage": product_analysis["Coupon_Count"].values,
    })

    print("\nCorrelation with Total Revenue:")
    correlations = {
        "Avg Price": analysis_metrics["Avg_Price"].corr(analysis_metrics["Revenue"]),
        "Total Quantity": analysis_metrics["Quantity"].corr(
            analysis_metrics["Revenue"]
        ),
        "Num Transactions": analysis_metrics["Num_Transactions"].corr(
            analysis_metrics["Revenue"]
        ),
        "Unique Customers": analysis_metrics["Unique_Customers"].corr(
            analysis_metrics["Revenue"]
        ),
        "Coupon Usage": analysis_metrics["Coupon_Usage"].corr(
            analysis_metrics["Revenue"]
        ),
    }

    for factor, corr in sorted(
        correlations.items(), key=lambda x: abs(x[1]), reverse=True
    ):
        print(f"  {factor}: {corr:.3f}")

    # Product category analysis by location
    print("\n" + "=" * 80)
    print("PRODUCT PERFORMANCE BY LOCATION (Top 5 Locations)")
    print("=" * 80)

    top_locations = merged_data["Location"].value_counts().head(5).index
    location_product = (
        merged_data[merged_data["Location"].isin(top_locations)]
        .groupby(["Location", "Product_Category"], observed=True)
        .agg({
            "Transaction_Revenue": ["sum", "mean"],
            "Quantity": "sum",
            "Transaction_ID": "count",
        })
        .round(2)
    )

    location_product.columns = [
        "Total_Revenue",
        "Avg_Revenue",
        "Total_Qty",
        "Num_Trans",
    ]
    location_product = location_product.sort_values("Total_Revenue", ascending=False)

    print("\nTop 3 Products per Location:")
    for location in top_locations:
        print(f"\n{location}:")
        loc_data = (
            location_product.loc[location]
            .sort_values("Total_Revenue", ascending=False)
            .head(3)
        )
        for idx, (product, row) in enumerate(loc_data.iterrows(), 1):
            print(f"  {idx}. {product}: ${row['Total_Revenue']:,.2f} revenue")

    # Seasonal analysis for top products
    print("\n" + "=" * 80)
    print("SEASONAL TRENDS FOR TOP 3 PRODUCTS")
    print("=" * 80)

    merged_data["Month"] = merged_data["Transaction_Date"].dt.to_period("M")
    top_3_categories = product_analysis.head(3).index

    for category in top_3_categories:
        print(f"\n{category}:")
        cat_monthly = (
            merged_data[merged_data["Product_Category"] == category]
            .groupby("Month")
            .agg({
                "Transaction_Revenue": "sum",
                "Quantity": "sum",
                "Transaction_ID": "count",
            })
            .round(2)
        )
        cat_monthly.columns = ["Revenue", "Quantity", "Transactions"]
        print(cat_monthly)

    # Coupon effectiveness for top products
    print("\n" + "=" * 80)
    print("COUPON EFFECTIVENESS BY PRODUCT")
    print("=" * 80)

    coupon_effect = (
        merged_data.groupby("Product_Category", observed=True)
        .apply(
            lambda x: pd.Series({
                "With_Coupon_Qty": x[x["Coupon_Status"] == "Used"]["Quantity"].mean(),
                "Without_Coupon_Qty": x[x["Coupon_Status"] != "Used"][
                    "Quantity"
                ].mean(),
                "With_Coupon_Rev": x[x["Coupon_Status"] == "Used"][
                    "Transaction_Revenue"
                ].mean(),
                "Without_Coupon_Rev": x[x["Coupon_Status"] != "Used"][
                    "Transaction_Revenue"
                ].mean(),
            })
        )
        .round(2)
    )

    coupon_effect = coupon_effect.sort_values("With_Coupon_Rev", ascending=False)
    print("\nQuantity and Revenue Impact of Coupons:")
    print(coupon_effect)

    # Visualizations
    print("\n" + "=" * 80)
    print("GENERATING VISUALIZATIONS...")
    print("=" * 80)

    # 1. Top and bottom products
    fig, axes = plt.subplots(2, 2, figsize=(18, 12))

    # Revenue by product
    product_rev = product_analysis.sort_values("Total_Revenue", ascending=True)
    axes[0, 0].barh(
        product_rev.index,
        product_rev["Total_Revenue"],
        color="steelblue",
        edgecolor="black",
    )
    axes[0, 0].set_xlabel("Total Revenue ($)", fontweight="bold")
    axes[0, 0].set_title("Product Performance by Total Revenue", fontweight="bold")
    axes[0, 0].grid(axis="x", alpha=0.3)

    # Average revenue per transaction
    product_avg_rev = product_analysis.sort_values("Avg_Revenue", ascending=True)
    axes[0, 1].barh(
        product_avg_rev.index,
        product_avg_rev["Avg_Revenue"],
        color="darkgreen",
        edgecolor="black",
    )
    axes[0, 1].set_xlabel("Average Revenue per Transaction ($)", fontweight="bold")
    axes[0, 1].set_title(
        "Product Performance by Avg Revenue per Transaction", fontweight="bold"
    )
    axes[0, 1].grid(axis="x", alpha=0.3)

    # Quantity sold
    product_qty = product_analysis.sort_values("Total_Quantity", ascending=True)
    axes[1, 0].barh(
        product_qty.index,
        product_qty["Total_Quantity"],
        color="orange",
        edgecolor="black",
    )
    axes[1, 0].set_xlabel("Total Quantity Sold (units)", fontweight="bold")
    axes[1, 0].set_title("Product Performance by Total Quantity", fontweight="bold")
    axes[1, 0].grid(axis="x", alpha=0.3)

    # Number of transactions
    product_trans = product_analysis.sort_values("Num_Transactions", ascending=True)
    axes[1, 1].barh(
        product_trans.index,
        product_trans["Num_Transactions"],
        color="red",
        alpha=0.7,
        edgecolor="black",
    )
    axes[1, 1].set_xlabel("Number of Transactions", fontweight="bold")
    axes[1, 1].set_title("Product Performance by Transaction Count", fontweight="bold")
    axes[1, 1].grid(axis="x", alpha=0.3)

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q7_product_performance.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 2. Success factor correlations
    fig, ax = plt.subplots(figsize=(12, 6))

    factors = list(correlations.keys())
    corr_values = list(correlations.values())
    colors = ["green" if x > 0 else "red" for x in corr_values]

    ax.barh(factors, corr_values, color=colors, alpha=0.7, edgecolor="black")
    ax.set_xlabel("Correlation with Total Revenue", fontweight="bold")
    ax.set_title("Success Factors Correlation Analysis", fontweight="bold")
    ax.axvline(x=0, color="black", linestyle="-", linewidth=0.8)
    ax.grid(axis="x", alpha=0.3)
    for i, v in enumerate(corr_values):
        ax.text(
            v + 0.02 if v > 0 else v - 0.02,
            i,
            f"{v:.3f}",
            va="center",
            fontweight="bold",
        )

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q7_success_factors.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 3. Top products by location heatmap
    fig, ax = plt.subplots(figsize=(14, 8))

    location_product_pivot = (
        merged_data[merged_data["Location"].isin(top_locations)]
        .groupby(["Location", "Product_Category"], observed=True)["Transaction_Revenue"]
        .sum()
        .unstack(fill_value=0)
    )

    sns.heatmap(
        location_product_pivot,
        annot=True,
        fmt=".0f",
        cmap="YlOrRd",
        cbar_kws={"label": "Total Revenue ($)"},
        ax=ax,
        linewidths=0.5,
    )
    ax.set_title("Product Revenue by Location Heatmap", fontweight="bold", fontsize=13)
    ax.set_xlabel("Product Category", fontweight="bold")
    ax.set_ylabel("Location", fontweight="bold")

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q7_location_product_heatmap.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 4. Seasonal trends for top 3 products
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    for idx, category in enumerate(top_3_categories):
        cat_monthly = (
            merged_data[merged_data["Product_Category"] == category]
            .groupby("Month")["Transaction_Revenue"]
            .sum()
        )
        cat_monthly_str = [str(m) for m in cat_monthly.index]

        axes[idx].plot(
            cat_monthly_str,
            cat_monthly.values,
            marker="o",
            linewidth=2.5,
            markersize=8,
            color="darkblue",
        )
        axes[idx].fill_between(
            range(len(cat_monthly)), cat_monthly.values, alpha=0.3, color="darkblue"
        )
        axes[idx].set_title(f"{category} - Monthly Revenue Trend", fontweight="bold")
        axes[idx].set_xlabel("Month", fontweight="bold")
        axes[idx].set_ylabel("Revenue ($)", fontweight="bold")
        axes[idx].grid(True, alpha=0.3)
        axes[idx].tick_params(axis="x", rotation=45)

    plt.suptitle(
        "Seasonal Trends for Top 3 Products", fontsize=14, fontweight="bold", y=1.02
    )
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q7_seasonal_trends.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Strategic recommendations
    print("\n" + "=" * 80)
    print("STRATEGIC RECOMMENDATIONS FOR INVENTORY & PROMOTIONS")
    print("=" * 80)

    top_product = product_analysis.index[0]
    top_revenue = product_analysis.iloc[0]["Total_Revenue"]
    avg_top_revenue = product_analysis.iloc[0]["Avg_Revenue"]

    recommendations = f"""
1. TOP PRODUCTS FOCUS
   Leading Product: {top_product}
   • Total Revenue: ${top_revenue:,.2f}
   • Avg Revenue per Transaction: ${avg_top_revenue:,.2f}
   • Action: Prioritize stock, premium shelf placement, featured promotions

2. INVENTORY MANAGEMENT STRATEGY
   • Stock top 3 products at 40-50% of inventory (80/20 rule)
   • Implement just-in-time restocking for high-volume products
   • Reduce inventory for bottom 5 products or discontinue slow movers
   • Monitor sales velocity by location - adjust stock allocation
   • Create regional variants based on location preferences

3. PROMOTIONAL STRATEGY
   • Bundle top performers with slower-moving products
   • Use top 3 products as loss leaders for store traffic
   • Implement dynamic pricing: higher margins for top performers
   • Cross-sell lower performers with top categories
   • Create combo deals to drive volume

4. PRODUCT-SPECIFIC TACTICS
   For Top Products (High Revenue):
   • Minimal discounting needed (coupons reduce margins)
   • Focus on availability and convenience
   • Premium pricing strategy
   • High-visibility placement

   For Middle Products:
   • Moderate promotional support
   • Bundle with top performers
   • Seasonal campaigns

   For Bottom Products:
   • Strategic discounting to clear inventory
   • Evaluate discontinuation
   • Test in limited locations only

5. LOCATION-BASED STRATEGY
   • Top 3 locations drive majority of revenue
   • Customize product mix by location preferences
   • Allocate promotional budget to top-performing locations
   • Underperforming locations: test different product assortment

6. COUPON OPTIMIZATION
   • Use coupons selectively for volume/quantity targets
   • Avoid coupons on naturally high-demand products
   • Target coupons to geographies/demographics with lower adoption

7. PERFORMANCE TARGETS
   • Quarterly revenue growth by product category
   • Inventory turnover ratio: maintain 6-8x annually for top products
   • Stock-out rate target: <2% for top performers
   • Margin targets: maintain 40%+ gross margin on top products
"""

    print(recommendations)

    return product_analysis, coupon_effect


if __name__ == "__main__":
    question_7()
