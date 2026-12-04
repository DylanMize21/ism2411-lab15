import pandas as pd
import matplotlib.pyplot as plt

# Load the cleaned sales data
df = pd.read_csv("data/clean_sales.csv")

# --EXERCISE 1--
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

#--EXERCISE 2--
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
