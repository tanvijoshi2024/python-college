import pandas as pd
data={
    "stud_name":["Rohit","Arya","Swara","Ketan"],
    "python":[78,85,94,82],
    "DSA":[89,45,96,79],
    "ADBMS":[63,65,68,69],
    "NT":[56,58,71,63]
}

df=pd.DataFrame(data)
print(df)

# data from properties
print(df.shape)
print(df.column)
print(df.dtypes)

#select one column
print(df["stud_name"])

#select multiple columns
print(df[["stud_name", "DSA"]])

#seect row
print(df.loc[0])
print(df.loc[1:3])
print(df.loc[0:2])
print(df.loc[0,"Python"])


#adding one more cloumn to data frame
df["total"]=df["Python"]+df["DSA"]+df["ADBMS"]+df["NT"]
print(df)

#renaming a column
df.rename(columns={"NT":"NET Tech"},inplace=True)
print(df)
#calculate average
df["Average"]=df[["Python","DSA","ADBMS","Net Tech"]].mean(axis=1)
print(df)
#drop a column
df.drop(columns=["Average"], inplace=True)
print(df)