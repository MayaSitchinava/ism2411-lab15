#Self-Assessment:
# 1. Looking at all four charts, someone who has never seen this dataset could state the key finding
#    within 10 seconds because each chart uses clear titles, descriptive axis labels, sorted bars/lines,
#    and appropriate chart types. Adding direct data value labels on top of the bars would make the exact
#    dollar figures even faster to read at a glance.
#
# 2. Findings with numbers and context:
#    - Q1 (Revenue by Region): The South region drove $600,986.69 in total revenue, which is 28.2% above
#      the regional average of $468,613.55.
#    - Q2 (Monthly Revenue Trend): Month 12 (December) generated $200,429.03 in revenue, which is 25.9%
#      above the monthly average of $159,204.52.
#    - Q3 (Order Size Distribution): The mean order size ($412.69) is 185.7% higher than the median order
#      size ($144.47), showing a strongly right-skewed distribution where the median better reflects a typical order.
#
# 3. What felt difficult or unclear: Parsing dates into month numbers before grouping and remembering to
#    use .agg() with named aggregations required careful attention to syntax, as did verifying exact column
#    names before grouping. Practicing this complete load-aggregate-chart-save workflow made the capstone
#    process much clearer.


import matplotlib.pyplot as plt
import pandas as pd 

df = pd.read_csv("data/clean_sales.csv")

#Exercercise 1: Q1- Revenue by region
#Question: How does total revenue compare across regions?
region_rev = (
    df.groupby("region")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

plt.figure(figsize=(8, 5))
plt.bar(region_rev["region"], region_rev["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top_region = region_rev.iloc[0]
avg_region_rev = region_rev["revenue"].mean()
pct_above = ((top_region["revenue"] - avg_region_rev) / avg_region_rev) * 100

print("--- Exercise 1 Results ---")
print(region_rev)
print(
    f"Top Region: {top_region['region']} | Revenue: ${top_region['revenue']:,.2f} | "
    f"{pct_above:.1f}% above average"
)

#Takeaway: The South region generated the highest total revenue at $600,986.69 (28.2% above the regional average).

#Exercise 2: Q2 - Monthly revenue trend 
#Question: How does total revenue trend month by month across the year?
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month

monthly_rev = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1, 13), fill_value=0)
    .reset_index()
)

plt.figure(figsize=(8, 5))
plt.plot(monthly_rev["month"], monthly_rev["revenue"], marker="o", color="teal")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

avg_monthly = monthly_rev["revenue"].mean()
peak_row = monthly_rev.loc[monthly_rev["revenue"].idxmax()]
pct_above_avg = ((peak_row["revenue"] - avg_monthly) / avg_monthly) * 100

print("\n--- Exercise 2 Results ---")
print(monthly_rev)
print(
    f"Peak Month: {int(peak_row['month'])} | Revenue: ${peak_row['revenue']:,.2f} | "
    f"{pct_above_avg:.1f}% above average"
)

# Takeaway: Month 12 (December) was the peak revenue month at $200,429.03, which is 25.9% above the monthly average.

#Exercise 3: Q3 - Order size distribution
#Question: How are individual order sizes distributed, and is the distribution skewed?
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="coral", edgecolor="black")
plt.title("Distribution of Order Sizes (Revenue)")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print("\n--- Exercise 3 Results ---")
print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size:   ${mean_order:,.2f}")

# Takeaway: The order size distribution is strongly right-skewed (mean of $412.69 vs. median of $144.47), so a business analyst should rely on the median rather than the mean to describe a typical order size.

#Exercise 4: Q4 - Your own business question
# Question: Which product categories generate the highest total revenue? 
aov_by_region = (
    df.groupby("region")["revenue"]
    .mean()
    .reset_index()
    .sort_values("revenue", ascending=True)
)

plt.figure(figsize=(8, 5))
plt.barh(aov_by_region["region"], aov_by_region["revenue"], color="mediumseagreen")
plt.title("Average Order Value (AOV) by Region")
plt.xlabel("Average Order Value ($)")
plt.ylabel("Region")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# Justification: A horizontal bar chart is well-suited for comparing Average Order Value across regions because it clearly highlights differences in customer spending per transaction, helping managers distinguish high-ticket markets from high-volume markets.

#Exercise 5: Seaborn version 
# How does total revenue compare across regions using Seaborn?
import seaborn as sns

plt.figure(figsize=(8, 5))
sns.barplot(
    data=region_rev,
    x="region",
    y="revenue",
    hue="region",
    palette="Blues_d",
    legend=False,
)
plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# Seaborn Comparison: Seaborn's barplot applies cleaner default styling and built-in color palettes automatically without manually specifying single colors, while accepting a DataFrame directly via the data, x, and y parameters.

#Exercise 6: Multiple aggregations
#Question: How do total revenue, order count, and average order value compare across regions? 
region_summary = df.groupby("region")["revenue"].agg(
    total_revenue="sum",
    order_count="count"
)
region_summary["avg_order_value"] = (
    region_summary["total_revenue"] / region_summary["order_count"]
)

print("\n--- Exercise 6 Results ---")
print(region_summary)

# Answer: The South region has the most orders (1,439 orders), while the North region has the highest average order value ($457.37 per order).
