import pandas as pd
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