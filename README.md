# Sales Data Analysis - Business Case Study

## Project Overview

This project analyzes sales transaction data from **January 1, 2019** to **December 31, 2019** to derive actionable business insights across customer acquisition, retention, revenue optimization, and marketing effectiveness.

## Entity-Relationship Diagram

```mermaid
erDiagram
    ONLINE_SALES ||--|| CUSTOMERS_DATA : "has"
    ONLINE_SALES ||--o| DISCOUNT_COUPON : "may use"
    ONLINE_SALES ||--|| TAX_AMOUNT : "has"
    ONLINE_SALES }o--|| MARKETING_SPEND : "influenced by"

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
     - `CustomerID` → CUSTOMERS_DATA
     - `Product_Category` → TAX_AMOUNT
     - `Product_Category`, `Month` → DISCOUNT_COUPON
     - `Transaction_Date` → MARKETING_SPEND

2. **CUSTOMERS_DATA** (Dimension Table)
   - Primary Key: `CustomerID`
   - Relationship: One customer can have many transactions

3. **DISCOUNT_COUPON** (Dimension Table)
   - Composite Primary Key: `Month`, `Product_Category`
   - Relationship: Optional (not all transactions use coupons)

4. **TAX_AMOUNT** (Dimension Table)
   - Primary Key: `Product_Category`
   - Relationship: Each product category has a specific GST rate

5. **MARKETING_SPEND** (Dimension Table)
   - Primary Key: `Date`
   - Relationship: Daily marketing spend influences transactions on that date

## Cardinality

- **ONLINE_SALES ↔ CUSTOMERS_DATA**: Many-to-One (Many transactions belong to one customer)
- **ONLINE_SALES ↔ DISCOUNT_COUPON**: Many-to-One (Optional - transactions may or may not use coupons)
- **ONLINE_SALES ↔ TAX_AMOUNT**: Many-to-One (Each product category has one GST rate)
- **ONLINE_SALES ↔ MARKETING_SPEND**: Many-to-One (Multiple transactions on the same date influenced by that day's marketing spend)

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

### 4. Marketing_Spend.csv (Dimension Table)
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
