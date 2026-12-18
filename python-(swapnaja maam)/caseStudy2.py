import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#load dataset
crashes=sns.load_dataset("car_crashes")
print(crashes.head())

#1.Create a NumPy array of total crashes from the dataset.
total_np=crashes['total'].to_numpy()
print("1.NumPy array of total crashes(first 5 values):")
print(total_np[:5],"\n")

#2.Create a Series for alcohol-related crashes (alcohol)
alcohol_series=pd.Series(crashes["alcohol"])
print("2. Alcohol series")
print(alcohol_series.head(),"\n")

#3.Check for missing values and fill missing entries in not_distracted using the column mean.
missing_not_distracted=crashes["not_distracted"].isna().sum()
mean_not_distracted=crashes["not_distracted"].mean()
crashes["not_distracted"]=crashes["not_distracted"].fillna(mean_not_distracted)
print("3. missing values in 'not_distracted':",missing_not_distracted)
print("Filled missing values with mean:",mean_not_distracted,"\n")

#4.Select all rows where speeding rate is greater than median.
median_speeding=crashes["speeding"].median()
high_speeding=crashes[crashes["speeding"]>median_speeding]
print("4. ROws where speeding >median:")
print(high_speeding.head(),"\n")

#5.Plot a scatter plot of alcohol vs speeding
plt.figure(figsize=(8,6))
plt.scatter(crashes['alcohol'],crashes['speeding'])
plt.xlabel('Alcohol related crashes (%)')
plt.ylabel('Speeding Rate(%)')
plt.title('Scatter Plot: Alcohol vs Speeding')
plt.grid(True)
plt.show()

#bar graph
top_5 = crashes.sort_values(by="total", ascending=False).head(10)

plt.figure(figsize=(0, 6))
plt.bar(top_5["abbrev"], top_5["total"], color="teal", edgecolor="black")
plt.xlabel("State Abbreviation")
plt.ylabel("Total Crashes (per billion miles)")
plt.title("Top 5 States by Total Car Crashes")
plt.tight_layout()
plt.show()