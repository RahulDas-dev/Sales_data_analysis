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


> For complete dataset documentation including data schema, relationships, primary/foreign keys, and cardinality, please refer to [`dataset_descroption.md`](./dataset_descroption.md)



## Business Questions Analyzed

> [!NOTE]
> The project addresses **20 comprehensive business questions** across the following key areas:

<table>
<tr>
<td width="50%">

### Customer Acquisition & Retention
- Identify months with highest/lowest acquisition
- Analyze monthly acquisition patterns
- Identify periods with strongest/weakest retention
- Analyze customer behavior during high-retention months

### Revenue Analysis
- Compare revenue from new vs existing customers
- Analyze coupon usage and revenue relationship
- Identify top-performing products and success factors

### Marketing Effectiveness
- Analyze marketing spend vs revenue relationship
- Evaluate campaign effectiveness and ROI
- Identify resource reallocation opportunities

</td>
<td width="50%">

### Customer Segmentation
- Segment customers using RFM analysis (Premium, Gold, Silver, Standard)
- Analyze revenue contribution by segment
- Develop targeted retention strategies

### Cohort Analysis
- Group customers by first purchase month
- Analyze retention rates across cohorts
- Estimate customer lifetime value by acquisition period

### Hypothesis Testing
- Test if coupon usage affects transaction value
- Analyze purchase behavior across demographics
- Test customer tenure impact on purchase frequency
- Analyze delivery charges and order behavior
- Evaluate tax and delivery charges influence on spending

### Trend Analysis
- Identify seasonal trends by category and location
- Analyze daily sales trends for high/low performing days

</td>
</tr>
</table>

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


## Author

RahulDas-dev

## License

This project is part of a business case study analysis.
