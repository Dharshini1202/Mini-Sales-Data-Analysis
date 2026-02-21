import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

# -------------------------------------------------
# 1. Load Dataset
# -------------------------------------------------
df = pd.read_csv("data/sales_data.csv")

# -------------------------------------------------
# 2. Create Sales_Amount Column
# -------------------------------------------------
df["Sales_Amount"] = df["Quantity"] * df["Unit_Price"]

# -------------------------------------------------
# 3. Calculations
# -------------------------------------------------

total_sales = df["Sales_Amount"].sum()

# Monthly Sales
monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

monthly_sales = monthly_sales.reindex(month_order).dropna()

# Product-wise Sales
product_sales = df.groupby("Product_Name")["Sales_Amount"].sum()

# Category-wise Sales
category_sales = df.groupby("Category")["Sales_Amount"].sum()

# -------------------------------------------------
# 4. Insights
# -------------------------------------------------

best_product = df.groupby("Product_Name")["Quantity"].sum().idxmax()
top_revenue_product = product_sales.idxmax()
highest_month = monthly_sales.idxmax()
lowest_month = monthly_sales.idxmin()

# -------------------------------------------------
# 5. Professional Visualization Report
# -------------------------------------------------

plt.style.use("seaborn-v0_8")

fig = plt.figure(figsize=(16, 10))

fig.suptitle(
    "Mini Sales Data Analysis Report",
    fontsize=22,
    fontweight="bold",
    y=0.94
)

gs = gridspec.GridSpec(2, 2)

# ---------------- Summary ----------------
ax1 = fig.add_subplot(gs[0, 0])
ax1.axis("off")

summary_text = f"""
Total Sales: ₹ {total_sales:,.0f}

Best Selling Product (Quantity): {best_product}
Top Revenue Product: {top_revenue_product}

Highest Sales Month: {highest_month}
Lowest Sales Month: {lowest_month}
"""

ax1.text(0.05, 0.55, summary_text, fontsize=13)

# ---------------- Line Chart ----------------
ax2 = fig.add_subplot(gs[0, 1])

ax2.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker='o',
    linewidth=2
)

ax2.set_title("Monthly Sales Trend", fontsize=15, pad=12)
ax2.set_xlabel("Month")
ax2.set_ylabel("Sales (₹)")
ax2.ticklabel_format(style='plain', axis='y')

for i, value in enumerate(monthly_sales.values):
    ax2.text(
        i,
        value,
        f"{value:,.0f}",
        ha='center',
        va='bottom',
        fontsize=9
    )

# ---------------- Bar Chart ----------------
ax3 = fig.add_subplot(gs[1, 0])

bars = ax3.bar(
    product_sales.index,
    product_sales.values
)

ax3.set_title("Product-wise Sales", fontsize=15, pad=12)
ax3.set_ylabel("Sales (₹)")
ax3.ticklabel_format(style='plain', axis='y')

plt.setp(ax3.get_xticklabels(), rotation=30)

for bar in bars:
    height = bar.get_height()
    ax3.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        f"{height:,.0f}",
        ha='center',
        va='bottom',
        fontsize=9
    )

# ---------------- Pie Chart (Clean Version) ----------------
ax4 = fig.add_subplot(gs[1, 1])

explode = [
    0.05 if val < 0.05 * category_sales.sum() else 0
    for val in category_sales.values
]

wedges, autotexts, _ = ax4.pie(
    category_sales.values,
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.7,
    explode=explode
)

# Style percentages
for autotext in autotexts:
    autotext.set_fontsize(12)
    autotext.set_weight("bold")

# Add legend instead of overlapping labels
ax4.legend(
    wedges,
    category_sales.index,
    title="Category",
    loc="center left",
    bbox_to_anchor=(1, 0.5)
)

ax4.set_title(
    "Category-wise Sales Distribution",
    fontsize=15,
    pad=15
)

plt.tight_layout(rect=[0, 0, 1, 0.92])
plt.show()