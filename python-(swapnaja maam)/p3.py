#martrix multiplication
import numpy as np
A=np.array([
    [1,2],
    [3,4]
])
B=np.array([
    [2,3],
    [4,5]
])

print(A*B) #element wise multiplication
print(A@B) #Matrix multiplication

#print transpose
print(A.T)

#vector length
V=np.array([3,4])
print(np.linalg.norm(V))