#understanding series
import pandas as pd
marks=pd.Series([78,89,63,56])
print(marks)


#creating series with custom index
marks=pd.Series(
    [78,89,63,56],
    index=["Rohit","Arya","Swara","Ketan"]
)
print(marks)


print(marks["Rohit"])
print(marks["Ketan"])


#series operatiion
print(marks.mean())
print(marks.max())
print(marks.min())
print(marks.sum())


