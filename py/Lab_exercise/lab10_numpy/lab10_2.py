import numpy as np

a=np.ones((6,6))

b=np.zeros((4,4))

a[1:-1,1:-1]=b
print(a)
a[2:4,2:4]=9
print(a)

c=np.array([[[1, 2], [3, 4]], [[5, 6],[7, 8]]])

print(f"The second row of every 2D block: \n{c[: , 1, :]}")
c[: , 1, :]=[[99,99],[99,99]]
print(f"c after update: \n{c}")

B=a
print(f"B=a \n{B}")
print(f"B original: \n{B}")
a[:,:]=99
print(f"if we changed a,B will belike: \n{B}")

C=a.copy()
C[:,1]=0
print("C:\n",C)
print("a:\n",a)