# Lab 15
# Self-assessment
# 1. I believe they wouldn't be able to get each of the main points. What first caught my eye was the histogram having negative numbers and the way
# it is built make it hard to reach a main point. I think this chart should be rebuilt. But start by changing the data.
# 2. South made $577,071 in revenue, 58% above the average. December was the best month, making $195,215, 30% above monthly average. The
# typical order is $143, but the average is #389, so big orders are pushing the average up. 
# 3. The hardest part was manipulating the data. The data came with some errors and out of pattern entries which had to be corrected and an unlabeled region. 

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the clean data from Lab 14
df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])



# Exercise 1 - Q1
# Which region is making the most revenue? This shows where the business sells the most.
print("\n Exercise 1")
region_rev = df.groupby("region")["revenue"].sum().reset_index()
region_rev = region_rev.sort_values("revenue", ascending=False)

print(region_rev)

plt.figure(figsize=(10, 6))
plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png", dpi=150, bbox_inches="tight") # save before show or the file is blank
plt.show()

top_region = region_rev.iloc[0]
print(f"{top_region['region']} is the top region with ${top_region['revenue']:,.2f} in revenue.")


# Exercise 2 - Q2
# How does revenue change month to month? This shows the best and worst months of the year.
print("\n Exercise 2")
df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum().reset_index()
monthly["month"] = monthly["month"].astype(int) # some orders have no date, so month came out as 1.0, 2.0... this makes it 1, 2...

print(monthly)

plt.figure(figsize=(12, 6))
plt.plot(monthly["month"], monthly["revenue"], marker="o", color="darkgreen")
plt.title("Monthly Revenue Trend (2025)")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13)) # show all 12 months
plt.savefig("charts/q2_monthly_trend.png", dpi=150, bbox_inches="tight")
plt.show()

peak = monthly.loc[monthly["revenue"].idxmax()]
avg_month = monthly["revenue"].mean()
pct_above = (peak["revenue"] - avg_month) / avg_month * 100
print(f"Month {int(peak['month'])} was the peak with ${peak['revenue']:,.2f}, {pct_above:.1f}% above the monthly average.")


 
# Exercise 3 + 5 - Q3
# How big is a typical order? This shows if most orders are small or if big orders are common.
# Exercise 5: Seaborn version of Q3 (sns.histplot instead of plt.hist)
# seaborn adds a cleaner look with edges on the bars and
# takes the same amount of code, it also can add a smooth curve (kde) with one setting.
print("\n Exercise 3")
plt.figure(figsize=(10, 6))
sns.histplot(df["revenue"], bins=20, color="coral")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png", dpi=150, bbox_inches="tight")
plt.show()

print(f"Median order: ${df['revenue'].median():.2f}")
print(f"Mean order: ${df['revenue'].mean():.2f}")
# The distribution is right-skewed: most orders are small but a few big orders pull the mean ($388.70)
# way above the median ($143.00), so an analyst should use the median to describe a typical order.


# Exercise 4 - Q4
# Which product categories are making the most revenue?
# A manager would use this to decide which products to stock and promote.
# bar chart because product categories are separate groups
# and a bar makes it easy to compare their totals side by side.

print("\n Exercise 4")
cat_rev = df.groupby("product_category")["revenue"].sum().reset_index()
cat_rev = cat_rev.sort_values("revenue", ascending=False)

print(cat_rev)

plt.figure(figsize=(10, 6))
plt.bar(cat_rev["product_category"], cat_rev["revenue"], color="purple")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")
plt.xticks(rotation=45)
plt.savefig("charts/q4_custom.png", dpi=150, bbox_inches="tight")
plt.show()



# Exercise 6 - Multiple aggregations in one call

print("\n Exercise 6")
region_summary = df.groupby("region").agg({"revenue": "sum", "order_id": "count"})
region_summary = region_summary.rename(columns={"order_id": "orders"})
region_summary["avg_order"] = region_summary["revenue"] / region_summary["orders"]

print(region_summary)
# Most orders: South with 1,465 orders.
# Highest average order value: North at about $423.57 per order.
