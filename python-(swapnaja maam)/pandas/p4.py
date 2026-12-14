import pandas as pd
df = pd.read_csv("python-(swapnaja maam)/pandas/sales.csv")

print(df)
#display last five records
print(df.tail())

#statistical summary
print(df.describe())
