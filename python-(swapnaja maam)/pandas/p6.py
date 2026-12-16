import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#student Names
students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

#Marks
marks=np.array([
    [78,85,94,82],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89],
    [89,69,76,89]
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

#line graph
plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
    linestyle="-",
    linewidth="1",
    markersize=8
)
plt.title("Subject wise average")
plt.xlabel("Subjects")
plt.ylabel("Average marks")

plt.ylim(0,100)
plt.grid(True)
plt.show()



#bar chart
plt.bar( #barh for horizontal bar graph
    students,
    std_avg,
    color=["blue","green","orange","purple","red"]
)
plt.title("Student wise average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0,100)
plt.grid(False)
plt.show()

#Multiple line plots
plt.plot(subjects,marks[0],marker="o",label="Charu")
plt.plot(subjects,marks[1],marker="s",label="Bharat")
plt.plot(subjects,marks[2],marker="^",label="Swara")
plt.plot(subjects,marks[3],marker="d",label="Ashish")
plt.plot(subjects,marks[0],marker="*",label="Rohan")

plt.title("Subject wise student average")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.grid(True)

plt.ylim(0,100)
plt.show()

#scatter plot-student performance
plt.scatter(
    sub_avg,
    sub_avg[:4],
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student Average")
plt.grid(True)
plt.show()

#scatter plot 2
study_hr=np.array([1,2,3,4,5,6,7])
stud_marks=np.array([40,78,56,85,60,96,74])
plt.scatter(study_hr,stud_marks,color="green")
plt.title("Scatter plot demonstration")
plt.xlabel("Study hours vs Marks")
plt.ylabel("Study hours")
plt.grid(True)
plt.show()

#Histogram
all_marks=marks.flatten() #multidimentional array is converted into one dimentional array
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of student marks")
plt.xlabel(" Marks")
plt.ylabel("Frequency")
plt.show()


