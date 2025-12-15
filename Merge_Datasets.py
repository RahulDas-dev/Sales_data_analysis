#!/usr/bin/env python
# coding: utf-8

# In[85]:


# !pip install pandas                [ For CSV data analysis]
# !pip install openpyxl              [ For xls file Pandas internal xls parser ]
# !pip install matplotlib seaborn    [ for plotting]

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", palette="Set3")

print(f"sys.version    - {sys.version} \n")
print(f"pandas.__version__ - {pd.__version__}")
print(f"npumpy.__version__ - {np.__version__}")


# In[86]:


dataset_dir = "./datasets"
customer_data = Path(dataset_dir) / "CustomersData.xlsx"
discount_deatils = Path(dataset_dir) / "Discount_Coupon.csv"
marketting_details = Path(dataset_dir) / "Marketing_Spend.csv"
online_sales = Path(dataset_dir) / "Online_Sales.csv"
tax_deatils = Path(dataset_dir) / "Tax_amount.xlsx"

all_files = [
    customer_data,
    discount_deatils,
    marketting_details,
    online_sales,
    tax_deatils,
]

if not Path(dataset_dir).is_dir() and all(item.parent == dataset_dir for item in all_files):
    print("dataset Dir is not Valid")


# ## Loading Online Sales Data

# In[98]:


sales_df = pd.read_csv(online_sales)

print("\n" + "=" * 80 + "\n")
print(f"online_sales_df shape {sales_df.shape} \n")
sales_df = sales_df.astype(
    {
        "CustomerID": "int64",
        "Transaction_ID": "int64",
        "Quantity": "int64",
        "Avg_Price": "float64",
        "Delivery_Charges": "float64",
        "Product_SKU": "category",
        "Product_Description": "category",
        "Product_Category": "category",
        "Coupon_Status": "category",
    }
)

# Convert Transaction_Date to datetime
sales_df["Transaction_Date"] = pd.to_datetime(sales_df["Transaction_Date"], errors="coerce")

sales_df.info()


# ## Loading Customer Data

# In[99]:


customer_df = pd.read_excel(customer_data)

print("\n" + "=" * 80 + "\n")
print(f"customer_df shape {customer_df.shape} \n")

customer_df["Gender"] = customer_df["Gender"].astype(dtype="category")
customer_df["Location"] = customer_df["Location"].astype(dtype="category")

customer_df.info()


# ## Loading Discount Data

# In[100]:


discount_df = pd.read_csv(discount_deatils)
print("\n" + "=" * 80 + "\n")
print(f"discount_df shape {discount_df.shape} \n")


discount_df["Month"] = discount_df["Month"].apply(lambda x: x.capitalize().strip()[:3])
discount_df["Month"] = discount_df["Month"].astype(dtype="category")
discount_df["Product_Category"] = discount_df["Product_Category"].astype(dtype="category")
discount_df["Coupon_Code"] = discount_df["Coupon_Code"].astype(dtype="category")
discount_df.info()


# ## Loading Marketing Data
#

# In[101]:


# Perform EDA for marketing details
marketing_df = pd.read_csv(marketting_details)

print("\n" + "=" * 80 + "\n")
print(f"marketing_df shape {marketing_df.shape} \n")

marketing_df["Date"] = pd.to_datetime(marketing_df["Date"])
marketing_df.info()


# ## Loading Tax data

# In[102]:


tax_df = pd.read_excel(tax_deatils)

print("\n" + "=" * 80 + "\n")
print(f"tax_df shape {tax_df.shape} \n")
tax_df["Product_Category"] = tax_df["Product_Category"].astype(dtype="category")
tax_df.info()


# ## Mergeing Sales , Customer , Discount, Tax

# In[103]:


df = sales_df.copy()

df = df.merge(customer_df, on="CustomerID", how="left")
df = df.merge(tax_df, on="Product_Category", how="left")
df["Transaction_Month"] = df["Transaction_Date"].dt.month_name().str[:3].str.capitalize().str.strip()
df["Transaction_Month"] = df["Transaction_Month"].astype(dtype="category")

df = df.merge(
    discount_df,
    left_on=["Transaction_Month", "Product_Category"],
    right_on=["Month", "Product_Category"],
    how="left",
)

df = df.drop(columns=["Month"])


# In[112]:


print("\n" + "=" * 80 + "\n")
print(f"Mergeed DF shape {df.shape} \n")
df.info()


# In[114]:


print("\n" + "=" * 80 + "\n")
print("Null Count of Merged DF [DF]\n")
df.isnull().sum()


# In[115]:


del sales_df, customer_df, tax_df, discount_df


# In[ ]:
