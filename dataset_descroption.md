# Dataset Description

Transaction data has been provided from **1st Jan 2019** to **31st Dec 2019**. 


## Data Schema

### 1. Online_Sales.csv (Fact Table)
Transaction-level point of sales data

| Column | Type | Description |
|--------|------|-------------|
| CustomerID | Integer | Customer unique identifier |
| Transaction_ID | Integer | Transaction unique identifier |
| Transaction_Date | Date | Date of transaction |
| Product_SKU | String | Unique product ID |
| Product_Description | String | Product description |
| Product_Category | String | Product category |
| Quantity | Integer | Number of items ordered |
| Avg_Price | Float | Price per unit |
| Delivery_Charges | Float | Delivery charges |
| Coupon_Status | String | Discount coupon applied status |

### 2. Customers_Data.csv (Dimension Table)
Customer demographics

| Column | Type | Description |
|--------|------|-------------|
| CustomerID | Integer | Customer unique identifier |
| Gender | String | Customer gender |
| Location | String | Customer location |
| Tenure_Months | Integer | Customer tenure in months |

### 3. Discount_Coupon.csv (Dimension Table)
Discount coupons by category and month

| Column | Type | Description |
|--------|------|-------------|
| Month | Date | Month when discount was applied |
| Product_Category | String | Product category |
| Coupon_Code | String | Coupon code |
| Discount_pct | Float | Discount percentage |

### 4. Marketing_Spend.csv (Independent Dimension Table)
Daily marketing expenses across channels

| Column | Type | Description |
|--------|------|-------------|
| Date | Date | Date |
| Offline_Spend | Float | Offline marketing spend (TV, Radio, Newspapers, hoardings) |
| Online_Spend | Float | Online marketing spend (Google, Facebook, etc.) |

### 5. Tax_Amount.csv (Dimension Table)
GST information by product category

| Column | Type | Description |
|--------|------|-------------|
| Product_Category | String | Product category |
| GST | Float | GST percentage |

---

## Dataset Relationships

### Primary Keys and Foreign Keys

1. **ONLINE_SALES** (Fact Table)
   - Primary Keys: `Transaction_ID`
   - Foreign Keys: 
     - `CustomerID` → CUSTOMERS_DATA.CustomerID
     - `Product_Category` → TAX_AMOUNT.Product_Category
   - Analytical Joins (not FK constraints):
     - `Transaction_Date (Month)` + `Product_Category` → DISCOUNT_COUPON (Month, Product_Category)
     - Note: `Coupon_Status` is just an indicator field, not a foreign key

2. **CUSTOMERS_DATA** (Dimension Table)
   - Primary Key: `CustomerID`
   - Relationship: One customer can have many transactions (1:N)

3. **DISCOUNT_COUPON** (Dimension Table)
   - Composite Primary Key: `Month`, `Product_Category`
   - Relationship: Joined with ONLINE_SALES using month extracted from `Transaction_Date` and `Product_Category`
   - Note: Optional relationship - not all transactions use discount coupons

4. **TAX_AMOUNT** (Dimension Table)
   - Primary Key: `Product_Category`
   - Relationship: Each product category has one GST rate (1:N with ONLINE_SALES)

5. **MARKETING_SPEND** (Independent Dimension Table)
   - Primary Key: `Date`
   - Relationship: **No direct FK relationship** with ONLINE_SALES
   - Analytical Join: `Transaction_Date` = `Date` for analysis purposes only

### Cardinality

- **ONLINE_SALES ↔ CUSTOMERS_DATA**: Many-to-One via `CustomerID` (Many transactions belong to one customer)
- **ONLINE_SALES ↔ DISCOUNT_COUPON**: Many-to-One via `Month` + `Product_Category` (Optional - joined analytically, not all transactions use coupons)
- **ONLINE_SALES ↔ TAX_AMOUNT**: Many-to-One via `Product_Category` (Each product category has one GST rate)
- **MARKETING_SPEND**: Independent table - joined via `Date` matching for analytical purposes only
