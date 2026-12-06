import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
n = int(input("Enter number of records: ").strip())
records = []
for i in range(n):
    data = input(f"Enter Record {i+1} (Label Sales): ").strip().split()
    label = data[0]
    sales = float(data[1])
    records.append({"Label": label, "Sales": sales})
df = pd.DataFrame(records)
total_sales = df["Sales"].sum()
max_idx = df["Sales"].idxmax()
highest_label = df.loc[max_idx, "Label"]
highest_sales = df.loc[max_idx, "Sales"]
print(f"\nTotal Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker="o", linestyle="-", color="blue")
plt.title("Sales Trend Overview")
plt.xlabel("Category / Period")
plt.ylabel("Sales Value")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()
plt.figure(figsize=(8, 5))
sns.barplot(x="Label", y="Sales", data=df, order=df["Label"])
plt.title("Sales Comparison by Label")
plt.xlabel("Category / Period")
plt.ylabel("Sales Value")
plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()
print("Charts saved successfully as sales_line.png and sales_bar.png!")
