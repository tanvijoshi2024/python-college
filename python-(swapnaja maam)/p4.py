#sales analysis
import numpy as np
sales=np.array([
    [100,120,150,130,160],
    [80,95,84,57,69],
    [200,250,156,270,203]
])
products=np.array(["Laptop","Headphones","Mobile"])

#total sales per product
tot_sales=sales.sum(axis=1)
print(tot_sales)

#total sales per prodect per day
dtot_sales=sales.sum(axis=0)
print(dtot_sales)

