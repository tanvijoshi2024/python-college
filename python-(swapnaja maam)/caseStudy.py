import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load the tips dataset
tips=sns.load_dataset('tips')
print(tips.head())

#1. Extract total_bill and tip as numpy arrays.
total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()
print("Numpy ary-total_bill:",total_bill_np[:10])
print("tip:",tip_np[:10])


#2.detect missing values in the tip and total total_bill_np
missing_total_bill=tips['total_bill'].isna().sum()
missing_tip=tips['tip'].isna().sum()
print("\n Missing total_bill values:", missing_total_bill)
print("\n Missing tip values:",missing_tip)

#3.fill missing tip with the median
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)
print("\n Median tip:", median_tip)
print("Missing tip values after filling:",tips['tip'].isna())

#4. Rank customers by tip precentage:
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)
print("\n top 5 ranked customers by tip percentage:")
print(tips[['total_bill','tip','tip_percent','tip_rank']].head())

#5.Scatter plot: total bill vs tip.
plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('Total Bill ($)')
plt.ylabel('Tip($)')
plt.title('Scatter Plot: Total Bill vs Tip')
plt.grid(True)
plt.show()