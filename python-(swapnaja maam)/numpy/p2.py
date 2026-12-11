
#student performance analysis
import numpy as np
students=np.array(["sneha","harshita","Reva","Ketan","kira"])
print(students)

marks=np.array([
    [78,85,94,82],
    [89,45,96,79],
    [63,65,68,69],
    [56,58,71,63],
    [86,69,76,89]
])

#students wise average
stud_avg=marks.mean(axis=1)
print(stud_avg)

#subject wise average
sub_avg=marks.mean(axis=0)
print(sub_avg)

#students requiring acadamic support
at_risk=students[stud_avg<65]
print(at_risk)

#no of failed students
failed=(marks<40).sum(axis=1)
print(failed)

#highest marks of the student
highest =marks.max(axis=0)
print(highest)
hig=marks.max(axis=1)
print(hig)


#identify students scoring above 75% on average
top_stud=students[stud_avg>75]
print("Student above 75% are:",top_stud)

#count students who failes in each subject
failed=(marks<40).sum(axis=0)
print(failed)

#add 5 grace marks to all students
udpate_marks=np.clip(marks+5,0,100)