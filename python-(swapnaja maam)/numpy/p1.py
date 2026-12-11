import numpy as np
marks=np.array([78,85,53,95])
average=marks.mean()
print("Average:",average)

marks=np.array([90])
print(marks)
marks=np.array([78,85])
print(marks)

#two dimentional array
print(marks.ndim)
print(marks.shape)
print(marks.size)
print(marks.dtype)

print(np.zeros((3,3)))
print(np.ones((2,5)))
print(np.arrange(1,11))
print(np.linespace(0,100,5))


print(marks[0])
print(marks[:,0])
print(marks[1,2])
