import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("sales.csv")
print(df)

#calculate revenue for each order
df["Revenue"]=df["Quantity"]*df["Price"]
print(df)

#create category base on price
df["Price_Category"]=df["Price"].apply(
    lambda x:"Premium" if x>100
    else"Medium" if x>=30
    else"Budget"
)
print(df[["Product","Price","Price_Category"]])

#calculate discount and discounted price
#10% discount on all products
df["Discount"]=df["Price"]*0.10
df["Disc_Price"]=df["Price"]-df["Discount"]
print(df[[
    "Product",
    "Price",
    "Discount",
    "Disc_Price"
]])

#apply category specific discount
#electronics 10%
#Furniture 15%
#office supplies 15%
#stationary 8%
disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationary":0.08
}
df["Discount_Rate"]=df["Category"].map(disc_rates)
df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))
print(df[[
    "Product",
    "Category",
    "Price",
    "Discount_Rate",
    "Final_Price"
]])

##Grouping and aggrigation
#Calcu;late the revenue category wise
category_sales=df.groupby("Category")["Revenue"].sum()
print(category_sales)

#calculate total quantity soled category wise
category_qty=df.groupby("Category")["Quantity"].sum()
print(category_qty)

#calculate multiple aggregate values
category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("Revenue","sum"),
    Avg_order_revenue=("Revenue","mean"),
    Avg_Unit_price=("Price","mean")

)
print(category_report.round(2))

#overall sales summery
print("Total Revenue:",df["Revenue"].sum())
print("Total Quantity sold",df["Quantity"].sum())
print("Average revenue per order:",df["Revenue"].mean())
print("Highest order revenue:",df["Revenue"].max())
print("Lowest order revenue:",df["Revenue"].min())
print("Total orders:",df["OrderID"].count())

#concatenating dataframe
group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})
group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,95]
})
combined=pd.concat(
    [group1,group2],
    ignore_index=True
)


#Merging two dataframe
student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})
marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[87,84,96],
    "ADBMS":[56,91,88],
    "NT":[74,65,70],
})
result=pd.merge

#inner join
r1=pd.merge(student,marks,on="Rno",how="right")
print(r1)


#left join
r2=pd.merge(student,marks,on="Rno",how="left")
print(r2)

##DATE AND TIME DATA
#create a date column
sensor_data=pd.DataFrame({
    "Date":[
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00",
    ],
    "Temperature":[25,30,31,29,31],
    "Humidity":[65,60,58,63,61]
})
sensor_data["Date"]=pd.to_datetime(sensor_data["Date"])
print(sensor_data)

#extract date components
sensor_data["Day"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
sensor_data["Month"]=sensor_data["Date"].dt.month
sensor_data["Year"]=sensor_data["Date"].dt.year
print(sensor_data)

#Daily average temperature
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Temperature"].mean()
print(daily_avg)


## Data visualtization using Pandas
#Bar chart-Product revenue
df.groupby("Product")["Revenue"].sum().plot(
    kind="bar",
    title="Product wise Revenue"
)
plt.show()

#histogram -Distribution of temperature
sensor_data["Temperature"].plot(
    kind="hist",
    title="Temperature Distribution",
    bins=5
)
plt.show()

cat_summery=df.groupby("Category").agg(
    Total_order=("OrderID","count"),
    Total_Quantity=("Quantity","sum"),
    Total_revenue=("Revenue","sum"),
    Average_revenue=("Revenue","mean"),
    Average_price=("Price","mean")
)
print(cat_summery)

#compare catrgory wise quantity and reven us
cat_summery[["Total_Quantity","Total_revenue"]].plot(
    kind="bar",
    subplots=True,
    layout=(1,2),
    figsize=(12,5),
    legend=False
)
plt.tight_layout()
plt.show()

# top 5 product by revenue
product_revenue = (
    df.groupby("Product")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print(product_revenue)

product_revenue.plot(
    kind="barh",
    color="teal",
    edgecolor="black"
)
plt.title("top 5 products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.show()