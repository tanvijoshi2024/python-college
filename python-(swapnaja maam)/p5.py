#electricity consumption analysis
import numpy as np
consumption=np.array([
    [2.1,1.8, 1.5, 2.8],
    [ 3.6 ,4.5, 4.3, 4.9],
    [6.9, 9.6, 6.6, 6.7]  
])

#maximum consumption
peak=np.max(consumption)
peak_hour=np.argmax(consumption)

print("pear consumption:",peak)
print("per hour:", peak_hour)

#average consumption
print("average consumption:",np.mean(consumption))
print("Variation:",np.std(consumption))