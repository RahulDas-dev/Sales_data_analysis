"""
Question 4: Analyze customer behavior during high-retention months
=============================================================================
Analyze customer behavior during high-retention months and suggest ways
to replicate this success throughout the year.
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


def question_4():
    """
    Analyze customer behavior during high vs low retention months
    and identify success factors to replicate
    """
    print("\n" + "=" * 80)
    print("QUESTION 4: HIGH-RETENTION MONTH BEHAVIOR ANALYSIS")
    print("=" * 80)

    merged_data = load_and_merge_data()

    # Create cohort analysis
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

    # Get cohort sizes
    cohort_sizes = cohort_data[cohort_data["cohort_index"] == 0].set_index(
        "first_period"
    )["Customer_Count"]

    # Calculate retention rate
    cohort_data["cohort_size"] = cohort_data["first_period"].map(cohort_sizes)
    cohort_data["retention_rate"] = (
        cohort_data["Customer_Count"] / cohort_data["cohort_size"]
    )

    # Filter for retention only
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
    strongest_month = monthly_retention.loc[
        monthly_retention["retention_rate"].idxmax()
    ]
    weakest_month = monthly_retention.loc[monthly_retention["retention_rate"].idxmin()]

    print("\n" + "=" * 80)
    print("RETENTION ANALYSIS:")
    print("=" * 80)
    print(f"\nStrongest Retention Month: {strongest_month['Month']}")
    print(f"  Retention Rate: {strongest_month['retention_rate']:.2%}")

    print(f"\nWeakest Retention Month: {weakest_month['Month']}")
    print(f"  Retention Rate: {weakest_month['retention_rate']:.2%}")

    # Analyze customer behavior during high-retention month
    high_retention_period = strongest_month["Month"]
    weak_retention_period = weakest_month["Month"]

    print("\n" + "=" * 80)
    print("CUSTOMER BEHAVIOR DURING HIGH-RETENTION MONTHS")
    print("=" * 80)

    # Get customers acquired in high-retention month
    high_retention_customers = merged_data[
        merged_data["Transaction_Date"].dt.to_period("M") == high_retention_period
    ]

    # Analyze their behavior
    print("\nPURCHASE BEHAVIOR (High-Retention Month Cohort):")
    high_acq_analysis = (
        high_retention_customers.groupby("CustomerID")
        .agg({
            "Quantity": ["sum", "mean"],
            "Avg_Price": "mean",
            "Delivery_Charges": "mean",
            "Coupon_Status": lambda x: (x == "Used").sum(),  # Coupon usage count
            "Product_Category": "nunique",  # Unique categories purchased
            "Transaction_Date": "count",  # Number of transactions
        })
        .round(2)
    )

    high_acq_analysis.columns = [
        "Total_Quantity",
        "Avg_Quantity_Per_Trans",
        "Avg_Price",
        "Avg_Delivery_Charges",
        "Coupon_Usage_Count",
        "Unique_Categories",
        "Num_Transactions",
    ]

    print(
        f"   Average Transactions per Customer: {high_acq_analysis['Num_Transactions'].mean():.2f}"
    )
    print(
        f"   Average Total Quantity: {high_acq_analysis['Total_Quantity'].mean():.2f}"
    )
    print(f"   Average Price per Item: {high_acq_analysis['Avg_Price'].mean():.2f}")
    print(
        f"   Customers Using Coupons: {(high_acq_analysis['Coupon_Usage_Count'] > 0).sum()} / {len(high_acq_analysis)}"
    )
    print(
        f"   Coupon Usage Rate: {(high_acq_analysis['Coupon_Usage_Count'] > 0).sum() / len(high_acq_analysis):.2%}"
    )
    print(
        f"   Avg Unique Categories Purchased: {high_acq_analysis['Unique_Categories'].mean():.2f}"
    )

    # Compare with weak retention month
    print("\n" + "=" * 80)
    print("COMPARISON: WEAK-RETENTION MONTH COHORT")
    print("=" * 80)

    weak_retention_customers = merged_data[
        merged_data["Transaction_Date"].dt.to_period("M") == weak_retention_period
    ]

    print("\nPURCHASE BEHAVIOR (Weak-Retention Month Cohort):")

    weak_acq_analysis = (
        weak_retention_customers.groupby("CustomerID")
        .agg({
            "Quantity": ["sum", "mean"],
            "Avg_Price": "mean",
            "Delivery_Charges": "mean",
            "Coupon_Status": lambda x: (x == "Used").sum(),
            "Product_Category": "nunique",
            "Transaction_Date": "count",
        })
        .round(2)
    )

    weak_acq_analysis.columns = [
        "Total_Quantity",
        "Avg_Quantity_Per_Trans",
        "Avg_Price",
        "Avg_Delivery_Charges",
        "Coupon_Usage_Count",
        "Unique_Categories",
        "Num_Transactions",
    ]

    print("\nPURCHASE BEHAVIOR (Weak-Retention Month Cohort):")
    print(
        f"   Average Transactions per Customer: {weak_acq_analysis['Num_Transactions'].mean():.2f}"
    )
    print(
        f"   Average Total Quantity: {weak_acq_analysis['Total_Quantity'].mean():.2f}"
    )
    print(f"   Average Price per Item: {weak_acq_analysis['Avg_Price'].mean():.2f}")
    print(
        f"   Customers Using Coupons: {(weak_acq_analysis['Coupon_Usage_Count'] > 0).sum()} / {len(weak_acq_analysis)}"
    )
    print(
        f"   Coupon Usage Rate: {(weak_acq_analysis['Coupon_Usage_Count'] > 0).sum() / len(weak_acq_analysis):.2%}"
    )
    print(
        f"   Avg Unique Categories Purchased: {weak_acq_analysis['Unique_Categories'].mean():.2f}"
    )

    # Calculate differences
    print("\n" + "=" * 80)
    print("KEY DIFFERENCES (High vs Low Retention)")
    print("=" * 80)

    trans_diff = (
        (
            high_acq_analysis["Num_Transactions"].mean()
            - weak_acq_analysis["Num_Transactions"].mean()
        )
        / weak_acq_analysis["Num_Transactions"].mean()
    ) * 100
    qty_diff = (
        (
            high_acq_analysis["Total_Quantity"].mean()
            - weak_acq_analysis["Total_Quantity"].mean()
        )
        / weak_acq_analysis["Total_Quantity"].mean()
    ) * 100
    price_diff = (
        (high_acq_analysis["Avg_Price"].mean() - weak_acq_analysis["Avg_Price"].mean())
        / weak_acq_analysis["Avg_Price"].mean()
    ) * 100
    coupon_diff = (
        ((high_acq_analysis["Coupon_Usage_Count"] > 0).sum() / len(high_acq_analysis))
        - ((weak_acq_analysis["Coupon_Usage_Count"] > 0).sum() / len(weak_acq_analysis))
    ) * 100
    cat_diff = (
        (
            high_acq_analysis["Unique_Categories"].mean()
            - weak_acq_analysis["Unique_Categories"].mean()
        )
        / weak_acq_analysis["Unique_Categories"].mean()
    ) * 100

    print("\nDIFFERENTIAL FACTORS:")
    print(f"   Transaction Frequency: {trans_diff:+.2f}%")
    print(f"   Total Quantity Purchased: {qty_diff:+.2f}%")
    print(f"   Average Price per Item: {price_diff:+.2f}%")
    print(f"   Coupon Usage Rate: {coupon_diff:+.2f}%")
    print(f"   Unique Categories: {cat_diff:+.2f}%")

    # Category analysis for high-retention month
    print("\n" + "=" * 80)
    print("TOP PRODUCT CATEGORIES IN HIGH-RETENTION MONTH")
    print("=" * 80)

    category_sales = (
        high_retention_customers.groupby("Product_Category")
        .agg({"Quantity": "sum", "Avg_Price": "mean", "CustomerID": "nunique"})
        .round(2)
    )
    category_sales.columns = ["Total_Quantity", "Avg_Price", "Num_Customers"]
    category_sales = category_sales.sort_values("Total_Quantity", ascending=False)

    print("\nTop 5 Categories:")
    print(category_sales.head(5))

    # Category analysis by demographics
    print("\n" + "=" * 80)
    print("CATEGORY PURCHASES BY DEMOGRAPHICS (High-Retention Month)")
    print("=" * 80)

    # Top categories by Gender
    print("\nCategory Preferences by Gender:")
    gender_category = (
        high_retention_customers.groupby(["Gender", "Product_Category"], observed=True)
        .agg({"Quantity": "sum", "CustomerID": "nunique"})
        .reset_index()
        .rename(columns={"Quantity": "Total_Qty", "CustomerID": "Num_Customers"})
    )

    for gender in gender_category["Gender"].unique():
        print(f"\n  {gender}:")
        top_cats = gender_category[gender_category["Gender"] == gender].nlargest(
            3, "Total_Qty"
        )
        for idx, row in top_cats.iterrows():
            print(
                f"    - {row['Product_Category']}: {row['Total_Qty']:.0f} units from {row['Num_Customers']} customers"
            )

    # Top categories by Location
    print("\nCategory Preferences by Location:")
    location_category = (
        high_retention_customers.groupby(
            ["Location", "Product_Category"], observed=True
        )
        .agg({"Quantity": "sum", "CustomerID": "nunique"})
        .reset_index()
        .rename(columns={"Quantity": "Total_Qty", "CustomerID": "Num_Customers"})
    )

    for location in location_category["Location"].unique():
        print(f"\n  {location}:")
        top_cats = location_category[
            location_category["Location"] == location
        ].nlargest(3, "Total_Qty")
        for idx, row in top_cats.iterrows():
            print(
                f"    - {row['Product_Category']}: {row['Total_Qty']:.0f} units from {row['Num_Customers']} customers"
            )

    # Top categories by Tenure
    print("\nCategory Preferences by Customer Tenure:")
    tenure_bins = [0, 6, 12, 24, float("inf")]
    tenure_labels = ["0-6 months", "6-12 months", "12-24 months", "24+ months"]
    high_retention_customers["Tenure_Group"] = pd.cut(
        high_retention_customers["Tenure_Months"],
        bins=tenure_bins,
        labels=tenure_labels,
    )

    tenure_category = (
        high_retention_customers.groupby(
            ["Tenure_Group", "Product_Category"], observed=True
        )
        .agg({"Quantity": "sum", "CustomerID": "nunique"})
        .reset_index()
        .rename(columns={"Quantity": "Total_Qty", "CustomerID": "Num_Customers"})
    )

    for tenure in tenure_labels:
        print(f"\n  {tenure}:")
        top_cats = tenure_category[tenure_category["Tenure_Group"] == tenure].nlargest(
            3, "Total_Qty"
        )
        if len(top_cats) > 0:
            for idx, row in top_cats.iterrows():
                print(
                    f"    - {row['Product_Category']}: {row['Total_Qty']:.0f} units from {row['Num_Customers']} customers"
                )
        else:
            print("    - No data available")

    # ============================================================================
    # VISUALIZATION SECTION
    # ============================================================================
    print("\n" + "=" * 80)
    print("GENERATING VISUALIZATIONS...")
    print("=" * 80)

    # Visualize behavior comparison
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Transaction frequency comparison
    trans_data = [
        high_acq_analysis["Num_Transactions"].mean(),
        weak_acq_analysis["Num_Transactions"].mean(),
    ]
    axes[0, 0].bar(
        ["High Retention\nMonth", "Low Retention\nMonth"],
        trans_data,
        color=["green", "red"],
        alpha=0.7,
        edgecolor="black",
    )
    axes[0, 0].set_title("Average Transactions per Customer", fontweight="bold")
    axes[0, 0].set_ylabel("Number of Transactions", fontsize=11)
    axes[0, 0].grid(axis="y", alpha=0.3)

    # Quantity comparison
    qty_data = [
        high_acq_analysis["Total_Quantity"].mean(),
        weak_acq_analysis["Total_Quantity"].mean(),
    ]
    axes[0, 1].bar(
        ["High Retention\nMonth", "Low Retention\nMonth"],
        qty_data,
        color=["green", "red"],
        alpha=0.7,
        edgecolor="black",
    )
    axes[0, 1].set_title("Average Total Quantity Purchased", fontweight="bold")
    axes[0, 1].set_ylabel("Total Quantity", fontsize=11)
    axes[0, 1].grid(axis="y", alpha=0.3)

    # Coupon usage comparison
    coupon_data = [
        (high_acq_analysis["Coupon_Usage_Count"] > 0).sum()
        / len(high_acq_analysis)
        * 100,
        (weak_acq_analysis["Coupon_Usage_Count"] > 0).sum()
        / len(weak_acq_analysis)
        * 100,
    ]
    axes[1, 0].bar(
        ["High Retention\nMonth", "Low Retention\nMonth"],
        coupon_data,
        color=["green", "red"],
        alpha=0.7,
        edgecolor="black",
    )
    axes[1, 0].set_title("Coupon Usage Rate (%)", fontweight="bold")
    axes[1, 0].set_ylabel("Percentage of Customers", fontsize=11)
    axes[1, 0].set_ylim([0, 100])
    axes[1, 0].grid(axis="y", alpha=0.3)

    # Category diversity
    cat_data = [
        high_acq_analysis["Unique_Categories"].mean(),
        weak_acq_analysis["Unique_Categories"].mean(),
    ]
    axes[1, 1].bar(
        ["High Retention\nMonth", "Low Retention\nMonth"],
        cat_data,
        color=["green", "red"],
        alpha=0.7,
        edgecolor="black",
    )
    axes[1, 1].set_title("Average Unique Categories Purchased", fontweight="bold")
    axes[1, 1].set_ylabel("Number of Categories", fontsize=11)
    axes[1, 1].grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q4_behavior_comparison.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # ============================================================================
    # DEMOGRAPHIC CATEGORY VISUALIZATION
    # ============================================================================
    print("\nGenerating demographic category visualizations...")

    # 1. Category preference by Gender
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    for idx, gender in enumerate(gender_category["Gender"].unique()):
        data = gender_category[gender_category["Gender"] == gender].nlargest(
            5, "Total_Qty"
        )
        axes[idx].barh(
            data["Product_Category"],
            data["Total_Qty"],
            color="steelblue",
            edgecolor="black",
        )
        axes[idx].set_xlabel("Total Quantity", fontsize=11, fontweight="bold")
        axes[idx].set_title(
            f"Top 5 Categories - {gender} Customers", fontsize=12, fontweight="bold"
        )
        axes[idx].grid(axis="x", alpha=0.3)
        for i, v in enumerate(data["Total_Qty"]):
            axes[idx].text(v + 50, i, f"{v:.0f}", va="center", fontweight="bold")

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q4_category_by_gender.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 2. Category preference by Location
    locations = sorted(location_category["Location"].unique())
    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    axes = axes.flatten()

    for idx, location in enumerate(locations):
        data = location_category[location_category["Location"] == location].nlargest(
            5, "Total_Qty"
        )
        axes[idx].barh(
            data["Product_Category"],
            data["Total_Qty"],
            color="darkgreen",
            alpha=0.7,
            edgecolor="black",
        )
        axes[idx].set_xlabel("Total Quantity", fontsize=10, fontweight="bold")
        axes[idx].set_title(f"{location}", fontsize=11, fontweight="bold")
        axes[idx].grid(axis="x", alpha=0.3)
        for i, v in enumerate(data["Total_Qty"]):
            axes[idx].text(
                v + 30, i, f"{v:.0f}", va="center", fontsize=9, fontweight="bold"
            )

    # Hide extra subplot if needed
    if len(locations) < 6:
        axes[-1].set_visible(False)

    plt.suptitle(
        "Top 5 Categories by Location (High-Retention Month)",
        fontsize=14,
        fontweight="bold",
        y=1.00,
    )
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q4_category_by_location.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 3. Category preference by Tenure
    fig, axes = plt.subplots(2, 2, figsize=(16, 10))
    axes = axes.flatten()

    colors = ["#FF6B6B", "#4ECDC4", "#45B7D1", "#FFA07A"]
    for idx, tenure in enumerate(tenure_labels):
        data = tenure_category[tenure_category["Tenure_Group"] == tenure].nlargest(
            5, "Total_Qty"
        )
        if len(data) > 0:
            axes[idx].barh(
                data["Product_Category"],
                data["Total_Qty"],
                color=colors[idx],
                alpha=0.8,
                edgecolor="black",
            )
            axes[idx].set_xlabel("Total Quantity", fontsize=10, fontweight="bold")
            axes[idx].set_title(f"Tenure: {tenure}", fontsize=11, fontweight="bold")
            axes[idx].grid(axis="x", alpha=0.3)
            for i, v in enumerate(data["Total_Qty"]):
                axes[idx].text(
                    v + 20, i, f"{v:.0f}", va="center", fontsize=9, fontweight="bold"
                )
        else:
            axes[idx].text(0.5, 0.5, "No Data", ha="center", va="center", fontsize=12)
            axes[idx].set_title(f"Tenure: {tenure}", fontsize=11, fontweight="bold")

    plt.suptitle(
        "Top 5 Categories by Customer Tenure (High-Retention Month)",
        fontsize=14,
        fontweight="bold",
        y=1.00,
    )
    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q4_category_by_tenure.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # 4. Heatmap of Gender x Top Categories
    print("Generating gender-category heatmap...")

    gender_cat_matrix = (
        high_retention_customers.groupby(["Gender", "Product_Category"], observed=True)
        .agg({"Quantity": "sum"})
        .reset_index()
        .pivot(index="Product_Category", columns="Gender", values="Quantity")
        .fillna(0)
    )

    # Get top 10 categories
    top_cats = (
        high_retention_customers.groupby("Product_Category")["Quantity"]
        .sum()
        .nlargest(10)
        .index
    )
    gender_cat_matrix = gender_cat_matrix.loc[top_cats]

    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(
        gender_cat_matrix,
        annot=True,
        fmt=".0f",
        cmap="YlOrRd",
        cbar_kws={"label": "Total Quantity"},
        linewidths=0.5,
        linecolor="black",
        ax=ax,
    )
    ax.set_title(
        "Top 10 Categories Purchase Quantity by Gender (High-Retention Month)",
        fontweight="bold",
        fontsize=13,
        pad=20,
    )
    ax.set_xlabel("Gender", fontweight="bold", fontsize=11)
    ax.set_ylabel("Product Category", fontweight="bold", fontsize=11)

    plt.tight_layout()
    plt.savefig(
        Path(__file__).parent / "q4_gender_category_heatmap.png",
        dpi=300,
        bbox_inches="tight",
    )
    plt.show()

    # Strategic recommendations
    print("\n" + "=" * 80)
    print("STRATEGIC RECOMMENDATIONS TO REPLICATE HIGH-RETENTION SUCCESS")
    print("=" * 80)

    recommendations_report = f"""
1. PRODUCT CATEGORY FOCUS
   • Prioritize top categories from {high_retention_period}: {", ".join(category_sales.head(3).index.tolist())}
   • Create bundled offers combining high-performing categories
   • Leverage seasonal demand for these specific products

2. TRANSACTION FREQUENCY
   • High-retention customers averaged {high_acq_analysis["Num_Transactions"].mean():.2f} transactions vs {weak_acq_analysis["Num_Transactions"].mean():.2f} for low-retention
   • Implement post-purchase engagement campaigns within first 30 days
   • Send personalized recommendations after first purchase
   • Use email/push notifications to re-engage customers at key touchpoints

3. COUPON & DISCOUNT STRATEGY
   • High-retention cohort had {coupon_data[0]:.1f}% coupon usage vs {coupon_data[1]:.1f}% for low-retention
   • Strategic coupon placement on high-value items during onboarding
   • Create tiered discounts for repeat purchases
   • Offer time-limited promotions to encourage immediate action

4. PRODUCT DIVERSITY
   • Encourage cross-category purchases ({high_acq_analysis["Unique_Categories"].mean():.2f} categories avg in high-retention cohort)
   • Implement intelligent cross-sell recommendations
   • Create category discovery campaigns
   • Bundle products from complementary categories

5. ONBOARDING EXCELLENCE
   • Implement comprehensive onboarding for new customers
   • Ensure first purchase experience is excellent with clear communication
   • Quick follow-up communication within 24-48 hours post-purchase
   • Provide detailed product information and usage guides

6. SEASONAL & TIMING OPTIMIZATION
   • {high_retention_period} shows natural retention advantages
   • Replicate favorable conditions during other months through targeted campaigns
   • Identify external factors (holidays, events, weather, etc.)
   • Plan inventory and marketing around peak retention periods
"""

    print(recommendations_report)

    return monthly_retention, high_acq_analysis, weak_acq_analysis


if __name__ == "__main__":
    question_4()
