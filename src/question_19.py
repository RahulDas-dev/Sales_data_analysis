import matplotlib.pyplot as plt
import seaborn as sns
from analysis import load_and_merge_data


def question_19():
    """
    Identify seasonal trends in sales by category and location.

    Returns:
    --------
    dict: Insights on seasonal trends.
    """
    # Load merged data
    merged_data = load_and_merge_data()

    print("\n" + "=" * 100)
    print("QUESTION 19: SEASONAL TRENDS IN SALES BY CATEGORY AND LOCATION")
    print("=" * 100 + "\n")

    # Calculate Total_Revenue
    merged_data["Total_Revenue"] = (
        (merged_data["Quantity"] * merged_data["Avg_Price"])
        + merged_data["Delivery_Charges"]
        + merged_data["GST"]
    )

    # Extract month and year from Transaction_Date
    merged_data["YearMonth"] = merged_data["Transaction_Date"].dt.to_period("M")

    # Group by category, location, and month to calculate total revenue
    seasonal_data = (
        merged_data.groupby(["Product_Category", "Location", "YearMonth"])[
            "Total_Revenue"
        ]
        .sum()
        .reset_index()
    )

    # Pivot data for visualization
    pivot_data = seasonal_data.pivot_table(
        index="YearMonth",
        columns=["Product_Category", "Location"],
        values="Total_Revenue",
        fill_value=0,
    )

    # Reset index to make YearMonth a column
    pivot_data = pivot_data.reset_index()

    # Flatten MultiIndex columns by joining the tuples
    pivot_data.columns = [
        "_".join(map(str, col)).strip("_") if isinstance(col, tuple) else col
        for col in pivot_data.columns
    ]

    # Convert YearMonth from Period to string for compatibility with seaborn
    seasonal_data["YearMonth"] = seasonal_data["YearMonth"].astype(str)

    # Create two separate plots: one for Category, one for Location (stacked vertically)
    fig, axes = plt.subplots(2, 1, figsize=(14, 12))

    # Plot 1: Seasonal trends by Product Category
    category_data = (
        seasonal_data.groupby(["YearMonth", "Product_Category"])["Total_Revenue"]
        .sum()
        .reset_index()
    )
    sns.lineplot(
        data=category_data,
        x="YearMonth",
        y="Total_Revenue",
        hue="Product_Category",
        marker="o",
        ax=axes[0],
    )
    axes[0].set_title("Seasonal Trends in Sales by Product Category")
    axes[0].set_xlabel("Month")
    axes[0].set_ylabel("Total Revenue")
    axes[0].legend(title="Product Category", bbox_to_anchor=(1.05, 1), loc="upper left")
    axes[0].tick_params(axis="x", rotation=45)

    # Plot 2: Seasonal trends by Location
    location_data = (
        seasonal_data.groupby(["YearMonth", "Location"])["Total_Revenue"]
        .sum()
        .reset_index()
    )
    sns.lineplot(
        data=location_data,
        x="YearMonth",
        y="Total_Revenue",
        hue="Location",
        marker="o",
        ax=axes[1],
    )
    axes[1].set_title("Seasonal Trends in Sales by Location")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Total Revenue")
    axes[1].legend(title="Location", bbox_to_anchor=(1.05, 1), loc="upper left")
    axes[1].tick_params(axis="x", rotation=45)

    plt.tight_layout()
    plt.show()

    # Return insights
    return {
        "seasonal_data": seasonal_data,
        "category_data": category_data,
        "location_data": location_data,
    }


if __name__ == "__main__":
    analysis_results = question_19()
    print("\nAnalysis Results:", analysis_results)
