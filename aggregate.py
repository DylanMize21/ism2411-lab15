import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the cleaned sales data
df = pd.read_csv("data/clean_sales.csv")

# --EXERCISE 1 Chart: q1_revenue_by_region.png--
region_revenue = df.groupby("region")["revenue"].sum()

region_revenue = region_revenue.sort_values(ascending=False)

print("Revenue by Region:")
print(region_revenue)

region_revenue.plot(kind="bar", title="Revenue by Region")

plt.xlabel("Region")
plt.ylabel("Total Revenue")
plt.tight_layout()

plt.savefig("charts/q1_revenue_by_region.png")

plt.show()

#--EXERCISE 2 chart: q2_monthly_trend.png--
df["order_date"] = pd.to_datetime(df["order_date"])

df["month"] = df["order_date"].dt.to_period("M")

monthly_revenue = df.groupby("month")["revenue"].sum()

print("\nMonthly Revenue:")
print(monthly_revenue)

monthly_revenue.plot(kind="line", marker="o", title="Monthly Revenue Trend")

plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("charts/q2_monthly_trend.png")

plt.show()

#--EXERCISE 3-- chart: q3_order_distribution.png
plt.figure(figsize=(8, 5))

plt.hist(df["revenue"], bins=20, edgecolor="black")

plt.title("Distribution of Order Revenue")
plt.xlabel("Order Revenue")
plt.ylabel("Number of Orders")

plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

mean_revenue = df["revenue"].mean()
median_revenue = df["revenue"].median()

print("\nExercise 3: Order Revenue Distribution")
print("Mean Revenue:", round(mean_revenue, 2))
print("Median Revenue:", round(median_revenue, 2))

if mean_revenue > median_revenue:
    print("The distribution is likely right skewed.")
elif mean_revenue < median_revenue:
    print("The distribution is likely left skewed.")
else:
    print("The mean and median are equal.")

#--EXERCISE 4 chart: q4_custom.png--
# My question: Which product category generates the most revenue?

category_revenue = df.groupby("product_category")["revenue"].sum()
category_revenue = category_revenue.sort_values(ascending=False)

print("\nExercise 4: Revenue by Product Category")
print(category_revenue)

plt.figure(figsize=(9, 5))

category_revenue.plot(kind="barh", title="Revenue by Product Category")

plt.xlabel("Total Revenue")
plt.ylabel("Product Category")
plt.tight_layout()

plt.savefig("charts/q4_custom.png")
plt.show()

print("Top Revenue Category:", category_revenue.index[0])
print("Top Category Revenue:", round(category_revenue.iloc[0], 2))

#--EXERCISE 5 chart: q5_seaborn.png--

region_data = region_revenue.reset_index()

plt.figure(figsize=(8, 5))

sns.barplot(
    data=region_data,
    x="region",
    y="revenue"
)

plt.title("Regional Revenue Using Seaborn")
plt.xlabel("Region")
plt.ylabel("Total Revenue")
plt.tight_layout()

plt.savefig("charts/q5_seaborn.png")
plt.show()

print("\nExercise 5: Seaborn chart created.")
print("Seaborn makes it easier to customize chart appearance.")

#--EXERCISE 6--

regional_summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
)

regional_summary["average_order_value"] = (
    regional_summary["total_revenue"] /
    regional_summary["order_count"]
)

print("\nExercise 6: Regional Business Summary")
print(regional_summary)

print("\nRegion with the most orders:")
print(regional_summary["order_count"].idxmax())

print("\nRegion with the highest average order value:")
print(regional_summary["average_order_value"].idxmax())
