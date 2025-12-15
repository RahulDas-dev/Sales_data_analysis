"""
Business Case Study - Complete Analysis Pipeline
=================================================
Flat code structure: Data merging + all analyses combined
No classes, no function definitions - direct execution
"""

import pandas as pd
from pathlib import Path
import warnings

warnings.filterwarnings("ignore")


def load_and_merge_data():
    """
    Load all datasets and merge them into a single dataframe.

    Returns:
    --------
    pd.DataFrame
        Merged dataset with all tables combined
    """

    dataset_dir = Path(
        "C:/Users/rdas6/OneDrive/Desktop/codespace/scaler/Business_case_study_1/datasets"
    )

    print("\n" + "=" * 80)
    print("BUSINESS CASE STUDY - DATA LOADING AND MERGING")
    print("=" * 80 + "\n")

    print("STEP 1: Loading Datasets")
    print("-" * 80)

    # Load Online_Sales
    online_sales = pd.read_csv(dataset_dir / "Online_Sales.csv")
    online_sales["Transaction_Date"] = pd.to_datetime(online_sales["Transaction_Date"])
    online_sales["CustomerID"] = online_sales["CustomerID"].astype("int64")
    online_sales["Quantity"] = online_sales["Quantity"].astype("int64")
    online_sales["Avg_Price"] = online_sales["Avg_Price"].astype("float64")
    online_sales["Delivery_Charges"] = online_sales["Delivery_Charges"].astype(
        "float64"
    )
    online_sales["Product_Category"] = online_sales["Product_Category"].astype(
        "category"
    )
    online_sales["Coupon_Status"] = online_sales["Coupon_Status"].astype("category")
    print(
        f"✓ Online_Sales: {online_sales.shape[0]} rows, {online_sales.shape[1]} columns"
    )

    # Load CustomersData
    customers_data = pd.read_excel(dataset_dir / "CustomersData.xlsx")
    customers_data["CustomerID"] = customers_data["CustomerID"].astype("int64")
    customers_data["Gender"] = customers_data["Gender"].astype("category")
    customers_data["Location"] = customers_data["Location"].astype("category")
    customers_data["Tenure_Months"] = customers_data["Tenure_Months"].astype("int64")
    print(
        f"✓ CustomersData: {customers_data.shape[0]} rows, {customers_data.shape[1]} columns"
    )

    # Load Discount_Coupon
    discount_coupon = pd.read_csv(dataset_dir / "Discount_Coupon.csv")
    discount_coupon["Month"] = pd.to_datetime(
        discount_coupon["Month"], format="%Y-%m", errors="coerce"
    )
    discount_coupon["Discount_pct"] = discount_coupon["Discount_pct"].astype("float64")
    discount_coupon["Product_Category"] = discount_coupon["Product_Category"].astype(
        "category"
    )
    print(
        f"✓ Discount_Coupon: {discount_coupon.shape[0]} rows, {discount_coupon.shape[1]} columns"
    )

    # Load Tax_amount
    tax_amount = pd.read_excel(dataset_dir / "Tax_amount.xlsx")
    tax_amount["Product_Category"] = tax_amount["Product_Category"].astype("category")
    tax_amount["GST"] = tax_amount["GST"].astype("float64")
    print(f"✓ Tax_amount: {tax_amount.shape[0]} rows, {tax_amount.shape[1]} columns")

    # ========================================================================
    # STEP 2: MERGE ALL DATASETS
    # ========================================================================

    print("\n" + "=" * 80)
    print("STEP 2: Merging All Datasets")
    print("-" * 80)

    # Start with Online_Sales as base
    merged_data = online_sales.copy()
    print(f"Base (Online_Sales): {merged_data.shape[0]} rows")

    # Merge with CustomersData on CustomerID
    merged_data = merged_data.merge(customers_data, on="CustomerID", how="left")
    print(
        f"After merging CustomersData: {merged_data.shape[0]} rows, {merged_data.shape[1]} columns"
    )

    # Merge with Tax_amount on Product_Category
    merged_data = merged_data.merge(tax_amount, on="Product_Category", how="left")
    print(
        f"After merging Tax_amount: {merged_data.shape[0]} rows, {merged_data.shape[1]} columns"
    )

    # Create Month column for Discount_Coupon merge
    merged_data["Month"] = (
        merged_data["Transaction_Date"].dt.to_period("M").dt.to_timestamp()
    )

    # Merge with Discount_Coupon on Month and Product_Category
    merged_data = merged_data.merge(
        discount_coupon,
        left_on=["Month", "Product_Category"],
        right_on=["Month", "Product_Category"],
        how="left",
    )
    print(
        f"After merging Discount_Coupon: {merged_data.shape[0]} rows, {merged_data.shape[1]} columns"
    )

    print("\n✓ Merge completed!")
    print(
        f"Final merged dataset: {merged_data.shape[0]} rows × {merged_data.shape[1]} columns"
    )

    # Save merged data
    merged_data.to_csv(
        "C:/Users/rdas6/OneDrive/Desktop/codespace/scaler/Business_case_study_1/merged_data.csv",
        index=False,
    )
    print("✓ Merged data saved to CSV format")

    # Display merged data info
    print("\n" + "=" * 80)
    print("MERGED DATA INFORMATION")
    print("-" * 80)
    print("\nData Types:")
    print(merged_data.dtypes)

    print("\n\nMissing Values:")
    missing = merged_data.isnull().sum()
    if missing.sum() > 0:
        print(missing[missing > 0])
    else:
        print("No missing values!")

    print("\n\nFirst 5 Rows:")
    print(merged_data.head())

    return merged_data


# Call the function to get merged data
if __name__ == "__main__":
    merged_data = load_and_merge_data()
