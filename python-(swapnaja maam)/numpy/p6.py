#healthcare data analysis
import numpy as np
h_rate=np.array([
    [72,76,79],
    [74,85,90],
    [73,82,78]
])
#average heart rate of e3ach patient
print("Average heart rate of each patient:",h_rate.mean(axis=0))

#highest reading for each patient
print("heighest reading for each patient:",h_rate.max(axis=0))

#finf the reading above threshold value 80
print("Find th ereading above threashold value 80:",h_rate[h_rate>80])