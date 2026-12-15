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

