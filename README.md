# Sales Data Analysis - Business Case Study

## Project Overview

This project analyzes **toy dataset** of sales transaction data from **January 1, 2019** to **December 31, 2019** to derive actionable business insights across customer acquisition, retention, revenue optimization, and marketing effectiveness.

> **Note:** This is a toy dataset created for educational and analytical purposes as part of a business case study.

## Entity-Relationship Diagram

```mermaid
erDiagram
    ONLINE_SALES ||--|| CUSTOMERS_DATA : "has"
    ONLINE_SALES ||--o| DISCOUNT_COUPON : "may use"
    ONLINE_SALES ||--|| TAX_AMOUNT : "has"

    ONLINE_SALES {
        int CustomerID PK,FK
        int Transaction_ID PK
        date Transaction_Date
        string Product_SKU
        string Product_Description
        string Product_Category FK
        int Quantity
        float Avg_Price
        float Delivery_Charges
        string Coupon_Status
    }

    CUSTOMERS_DATA {
        int CustomerID PK
        string Gender
        string Location
        int Tenure_Months
    }

    DISCOUNT_COUPON {
        date Month PK,FK
        string Product_Category PK,FK
        string Coupon_Code
        float Discount_pct
    }

    TAX_AMOUNT {
        string Product_Category PK
        float GST
    }

    MARKETING_SPEND {
        date Date PK
        float Offline_Spend
        float Online_Spend
    }
```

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

## Cardinality

- **ONLINE_SALES ↔ CUSTOMERS_DATA**: Many-to-One via `CustomerID` (Many transactions belong to one customer)
- **ONLINE_SALES ↔ DISCOUNT_COUPON**: Many-to-One via `Month` + `Product_Category` (Optional - joined analytically, not all transactions use coupons)
- **ONLINE_SALES ↔ TAX_AMOUNT**: Many-to-One via `Product_Category` (Each product category has one GST rate)
- **MARKETING_SPEND**: Independent table - joined via `Date` matching for analytical purposes only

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

## Business Questions Analyzed

The project addresses 20 comprehensive business questions covering:

1. **Customer Acquisition & Retention** (Q1-Q4)
2. **Revenue Analysis** (Q5-Q7)
3. **Marketing Effectiveness** (Q8-Q9)
4. **Customer Segmentation** (Q10-Q11)
5. **Cohort Analysis** (Q12-Q13)
6. **Hypothesis Testing** (Q14-Q18)
7. **Trend Analysis** (Q19-Q20)

## Project Structure

```
Business_case_study_1/
├── datasets/
│   ├── Online_Sales.csv
│   ├── Customers_Data.csv
│   ├── Discount_Coupon.csv
│   ├── Marketing_Spend.csv
│   └── Tax_Amount.csv
├── analysis.py
├── question_1.py through question_20.py
├── Business_questions.md
├── dataset_descroption.md
├── Case_Study.ipynb
├── EDA.ipynb
└── README.md
```

## Technologies Used

- **Python 3.x**
- **pandas**: Data manipulation and analysis
- **matplotlib**: Data visualization
- **seaborn**: Statistical data visualization
- **scipy**: Statistical analysis and hypothesis testing

## Getting Started

1. Clone the repository
2. Install required dependencies:
   ```bash
   pip install pandas matplotlib seaborn scipy
   ```
3. Run individual question scripts:
   ```bash
   python question_1.py
   ```
4. Or explore the Jupyter notebooks for interactive analysis

## Key Insights

- Detailed analysis of customer behavior patterns
- Revenue optimization opportunities
- Marketing ROI and effectiveness metrics
- Customer segmentation strategies
- Seasonal and daily trend analysis

## Author

RahulDas-dev

## License

This project is part of a business case study analysis.
