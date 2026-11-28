# Sales Analysis - NZ Retail Company
# January to June

import pandas as pd

data = {
    "Month": ["January", "February", "March", "April", "May", "June"],
    "Revenue": [80000, 85000, 82000, 95000, 110000, 130000],
    "Products_Sold": [400, 420, 410, 450, 500, 550]
}

#Turn the data into a table (called a DataFrame)
df = pd.DataFrame(data)
print(df)

# PART A

# Total revenue for six months 
total_revenue = df["Revenue"].sum()
print("A1 Total revenue:", total_revenue)

# Average monthly revenue
average_revenue = df["Revenue"].mean()
print("A2 Average monthly revenue:", average_revenue)

# Month with the highest revenue
# idxmax() finds the row number of the biggest value
# loc then looks up the month name in that row
highest_row = df["Revenue"].idxmax()
highest_month = df.loc[highest_row, "Month"]
print("A3 Highest revenue month:", highest_month)

# Month with the lowest revenue
# idxmin() finds the row number of the smallest value
lowest_row = df["Revenue"].idxmin()
lowest_month = df.loc[lowest_row, "Month"]
print("A4 Lowest revenue month:", lowest_month)

# Total number of products sold
total_products = df["Products_Sold"].sum()
print("A5 Total products sold:", total_products)

# Average revenue per product for each month
# Divide Revenue by Products_Sold, row by row, and save it as a new column
# round(2) keeps 2 numbers after the decimal point
df["Revenue_Per_Product"] = (df["Revenue"] / df["Products_Sold"]).round(2)
print("A6 Revenue per product:")
print(df[["Month", "Revenue_Per_Product"]])

# Percentage increase in revenue from January to June
# Row 0 is January, row 5 is June
january_revenue = df.loc[0, "Revenue"]
june_revenue = df.loc[5, "Revenue"]
revenue_change = june_revenue - january_revenue
revenue_percent = (revenue_change / january_revenue) * 100
print("A7 Revenue increase from Jan to Jun:", round(revenue_percent, 2), "%")


# PART B - IDENTIFYING TRENDS

# Make a new column showing how much revenue changed
# compared with the month before.
# January has no month before it, so it shows NaN (meaning "empty").
df["Revenue_Change"] = df["Revenue"].diff()
print(df[["Month", "Revenue", "Revenue_Change"]])

# 1: Did revenue go up every month?
# Check if ANY change is below zero (a drop).
# If there is no drop, then revenue went up every month.
has_a_drop = (df["Revenue_Change"] < 0).any()
went_up_every_month = not has_a_drop
print("B1 Revenue went up every month?", went_up_every_month)

# 2: Which month had a drop compared with the month before?
# This keeps only the rows where the change is below zero
drop_months = df.loc[df["Revenue_Change"] < 0, "Month"]
print("B2 Month(s) with a drop:", list(drop_months))

# 3: Change from February to March
# Row 1 is February, row 2 is March
feb_revenue = df.loc[1, "Revenue"]
march_revenue = df.loc[2, "Revenue"]
feb_to_march_dollars = march_revenue - feb_revenue
feb_to_march_percent = (feb_to_march_dollars / feb_revenue) * 100
print("B3 Feb to Mar change in dollars:", feb_to_march_dollars)
print("B3 Feb to Mar change in percent:", round(feb_to_march_percent, 2), "%")

# 4: Did products sold go up from January to June?
january_products = df.loc[0, "Products_Sold"]
june_products = df.loc[5, "Products_Sold"]
products_percent = ((june_products - january_products) / january_products) * 100
print("B4 Products sold went up?", june_products > january_products)
print("B4 Products sold increase:", round(products_percent, 2), "%")

# 5: Did revenue per product go up from January to June?
january_per_product = df.loc[0, "Revenue_Per_Product"]
june_per_product = df.loc[5, "Revenue_Per_Product"]
per_product_percent = ((june_per_product - january_per_product) / january_per_product) * 100
print("B5 Revenue per product went up?", june_per_product > january_per_product)
print("B5 Revenue per product increase:", round(per_product_percent, 2), "%")


# ==========================================
# PART C - BUSINESS INTERPRETATION
# ==========================================

# THREE KEY FINDINGS
# 1. Sales grew up. Revenue went from $80,000 in January to $130,000
#    in June. June was best month and January was our lowest month.
# 2. Sales did not go up every month. March was the only month with a
#    drop. After March, sales grew every month, and the growth got bigger.
# 3. Revenue per product went up about 18.18% ($200.00 to $236.36).

# 2. Explain whether revenue growth appears to be associated with increasing 
#    sales volume, increasing average revenue per product, or both.
# Answer: Both. more products were sold AND each product brought in more money.
# Revenue grew faster (62.5%) than products sold (37.5%) because
# the money per product also went up. Most of the growth came from
# selling more products. Note: six months is a short time, so we can
# say these things happened together, but we cannot be sure why.

# TWO RECOMMENDATIONS
# 1. Find out the reasons why sales dropped in March, and plan for it next year.
#    For example, run a sale or special offer in slow months.
# 2. Get enough stock ready before busy months.
#    Products sold went up every month from April to June
#    (450, then 500, then 550). If sales keep growing, the shop could
#    run out of popular products. Check stock levels early and order
#    more before the busy months.