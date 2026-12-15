import pandas as pd
df = pd.read_csv("sales.csv")

print(df)
#display last five records
print(df.tail())

#statistical summary
print(df.describe())

#find unique value
print((df["Category"].unique()))

#counbt the occurance of each category
print(df["Category"].value_counts())

#filter th eproducts based on price>10000
ex_prod=df[df["Price"]>10000]
print(ex_prod)

#filter based on multiple conditions
result=df[(df["Category"]=="Electronics")(df["Price"]>100)]
print(result)

#sorted by product price
sorted_df=df.sorted_values(
    by="Price"
    ascending=False
)
print(sorted_df)

#sorted on multiple column
sor_df=df.sort_values(
    by=["Category","Price"],
    ascending=[True, False]
)
print(sor_df)

#handling missing values and duplicate data
data={
    "Name":["Rohan","Harshita","Tanay","Chitra","Chitra"],
    "Marks":[78,65,None,85,85],
    "Attendance":[72,56,42,None,None]
}
df=pd.DataFrame(data)
print(df)
#identify missing value
print(df.isnull())

#count the missing values in the column
print(df.isnull().sum)

#remove records containing missing values
clean_df=df.dropna()
print(clean_df)

#fill missing values
df["Marks"]=df["Marks"].fillna(df["Marks"].mean())
df["Attendance"]=["Attendance"].fillna(df["Attendance"].mean())
print(df)

#identify duplicate
print(df.duplicated())

#remove duplicates
df=df.drop_duplicates()
print(df)

