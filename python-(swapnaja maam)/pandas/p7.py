import pandas as pd
import matplotlib.pyplot as plt

#read sales dataset
df=pd.read_csv("sales.csv")
print(df.head())

#create revenue column
df["revenue"]=df["Quantity"]*df["Price"]
print(df)

#bar chart - category wise revenue
cat_revenue=df.groupby("Category")["revenue"].sum()
print(cat_revenue)
#visualization
cat_revenue.plot(
    kind="bar",
    color="purple",
    edgecolor="black"
)
plt.title("category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=30)
plt.show()

#pie chart
cat_qty=df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels=cat_qty.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Category wise quantity sold")
plt.show()

#histogram -product price distribution
plt.hist(
    df["Price"],
    bins=6,
    color="pink",
    edgecolor="black"
)
plt.title("Distribution of product price")
plt.xlabel(" product price")
plt.ylabel("no. of price")
plt.show()


#scatter plot-Quantity vs revenue
plt.scatter(
    df["Quantity"],
    df["revenue"],
    color="green",
    s=80
)
plt.title("Quantity vs Revenue")
plt.xlabel("Quantity")
plt.ylabel("Revenue")
plt.grid(True)
plt.show()


#line plot-Revenue by order
plt.plot(
    df["OrderID"],
    df["revenue"],
    color="yellow",
    marker="*"
)
plt.title("revenue across orders")
plt.xlabel("OrderID")
plt.ylabel("revenue")
plt.grid(True)
plt.show()