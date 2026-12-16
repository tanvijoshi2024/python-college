import pandas as np
import matplotlib.pyplot as plt
#student Names
students=np.array(["Charu","Bharat","Swara","Ashish"])

#Marks
marks=np.array([
    [78,85,94,82],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])

subjects=["Python","DSA","ADBMS","NT"]
print(marks)
print(subjects)

#calculate subject wise average
sub_avg=marks.mean(axis=0)

#calculate student wisr average
std_avg=marks.mean(axis=1)

print("Subject wise average:",sub_avg)
print("Student wise average",std_avg)
